import { escapeHtml } from '../dom.js';

/** Renderiza el estado visible del modelo de interrupciones compartidas. */
export function renderSimulator(state) {
  const lineClass = state.line ? 'line-high' : 'line-low';
  const lineText = state.line ? 'INT = 1 · nivel alto' : 'INT = 0 · nivel bajo';
  const controller = (id) => {
    const pending = state.pending.includes(id);
    const detected = state.detected.includes(id);
    return `<article class="controller-card ${pending ? 'controller-pending' : ''}"><div class="controller-head"><strong>Controlador ${id}</strong><span class="signal-dot ${pending ? 'dot-on' : ''}"></span></div><p>Pedido: <b>${pending ? 'pendiente' : 'sin pedido'}</b></p><p>CPU: <b>${detected ? 'detectado' : 'no detectado'}</b></p><div class="controller-actions"><button class="button button-quiet" data-action="request-${id}" ${pending ? 'disabled' : ''}>Solicitar INT</button><button class="button button-quiet" data-action="ack-${id}" ${!pending || !detected ? 'disabled' : ''}>Atender ${id}</button></div></article>`;
  };
  const events = [...state.events].reverse().map((event) => `<li class="event-${escapeHtml(event.kind)}">${escapeHtml(event.message)}</li>`).join('');
  return `
    <section class="page-heading"><p class="eyebrow">Laboratorio interactivo</p><h1>Simulador de interrupciones</h1><p>Dos controladores comparten una línea INT común. Observá qué sucede cuando las solicitudes se detectan por nivel o por flanco.</p></section>
    <section class="simulator-controls"><label>Modo de detección<select id="detection-mode"><option value="level" ${state.mode === 'level' ? 'selected' : ''}>Por nivel</option><option value="edge" ${state.mode === 'edge' ? 'selected' : ''}>Por flanco</option></select></label><button class="button button-primary" data-action="detect">CPU: detectar interrupción</button><button class="button button-quiet" data-action="poll">CPU: consultar estados</button><button class="button button-quiet" data-action="reset">Reiniciar</button></section>
    <section class="int-bus"><div class="bus-label">Línea compartida</div><div class="bus-line ${lineClass}"><span></span><strong>${lineText}</strong></div><p>La línea común es la operación OR de las salidas INT de los dos controladores.</p></section>
    <section class="controller-grid">${controller('A')}${controller('B')}</section>
    <section class="simulator-explanation"><h2>Qué observar</h2><p><strong>Por nivel:</strong> mientras INT permanezca en 1, la CPU puede volver a detectar la solicitud pendiente. Si atiende A y B sigue solicitando, la línea continúa alta y B puede detectarse después.</p><p><strong>Por flanco:</strong> la CPU detecta la transición 0→1. Si B activa su pedido cuando la línea ya está alta por A, no aparece un segundo flanco. Una rutina que solo atienda A podría dejar pendiente a B; consultar los registros de estado permite encontrarlo.</p><p class="model-caveat">Modelo didáctico: simplifica la prioridad y la identificación de la fuente de interrupción; no representa una CPU ni un PIC específico.</p></section>
    <section class="event-log"><div class="section-heading"><h2>Registro de eventos</h2><span>${state.events.length} eventos</span></div><ol>${events || '<li>Sin eventos todavía.</li>'}</ol></section>
  `;
}
