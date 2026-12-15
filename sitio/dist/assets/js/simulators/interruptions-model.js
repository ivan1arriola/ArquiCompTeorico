/**
 * Modelo didáctico de dos controladores que comparten una línea INT cableada por OR.
 * No emula una CPU ni un controlador de interrupciones completo.
 */
export function createInterruptionsModel(mode = 'level') {
  if (!['level', 'edge'].includes(mode)) {
    throw new TypeError('El modo debe ser "level" o "edge".');
  }

  let state = {
    mode,
    pending: [],
    detected: [],
    line: false,
    edgePending: false,
    events: [],
  };

  function record(message, kind = 'info') {
    state.events = [...state.events, { message, kind }].slice(-30);
  }

  function updateLine() {
    const nextLine = state.pending.length > 0;
    if (!state.line && nextLine) {
      state.edgePending = true;
      record('La línea INT común sube de 0 a 1.', 'signal');
    } else if (state.line && !nextLine) {
      state.edgePending = false;
      record('La línea INT común baja de 1 a 0.', 'signal');
    }
    state.line = nextLine;
  }

  function request(controller) {
    assertController(controller);
    if (state.pending.includes(controller)) {
      record(`El controlador ${controller} ya tiene un pedido pendiente.`, 'warning');
      return getState();
    }
    state.pending = [...state.pending, controller].sort();
    record(`El controlador ${controller} activa su pedido INT.`, 'request');
    updateLine();
    return getState();
  }

  function detect() {
    if (state.mode === 'level') {
      if (!state.line) {
        record('La CPU consulta la línea: INT está en 0.', 'muted');
        return { detected: false, controllers: [] };
      }
      state.detected = [...state.pending];
      record(`Detección por nivel: pedidos pendientes de ${state.detected.join(' y ')}.`, 'detected');
      return { detected: true, controllers: [...state.detected] };
    }

    if (!state.edgePending) {
      record('No hay un nuevo flanco 0→1. La CPU no recibe otro aviso.', 'warning');
      return { detected: false, controllers: [] };
    }
    state.edgePending = false;
    state.detected = [...state.pending];
    record(`Detección por flanco: la CPU captura ${state.detected.join(' y ')}.`, 'detected');
    return { detected: true, controllers: [...state.detected] };
  }

  function acknowledge(controller) {
    assertController(controller);
    if (!state.pending.includes(controller)) {
      record(`El controlador ${controller} no tiene un pedido pendiente.`, 'warning');
      return getState();
    }
    state.pending = state.pending.filter((item) => item !== controller);
    state.detected = state.detected.filter((item) => item !== controller);
    record(`La rutina de atención satisface el pedido del controlador ${controller}.`, 'service');
    updateLine();
    return getState();
  }

  function poll() {
    state.detected = [...state.pending];
    if (state.detected.length) {
      record(`La CPU consulta los registros de estado y encuentra ${state.detected.join(' y ')}.`, 'detected');
    } else {
      record('La consulta de estado no encuentra pedidos pendientes.', 'muted');
    }
    return { detected: state.detected.length > 0, controllers: [...state.detected] };
  }

  function reset() {
    state = { mode, pending: [], detected: [], line: false, edgePending: false, events: [] };
    record('Simulación reiniciada.', 'muted');
    return getState();
  }

  function assertController(controller) {
    if (!['A', 'B'].includes(controller)) {
      throw new TypeError('El controlador debe ser A o B.');
    }
  }

  function getState() {
    return {
      mode: state.mode,
      pending: [...state.pending],
      detected: [...state.detected],
      line: state.line,
      edgePending: state.edgePending,
      events: state.events.map((event) => ({ ...event })),
    };
  }

  return { request, detect, acknowledge, poll, reset, getState };
}
