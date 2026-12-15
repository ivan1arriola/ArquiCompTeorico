/** Aplica los filtros visibles (tema, evaluación, curso y tipo) al banco de preguntas. */
export function filterQuestions(questions, filters = {}) {
  const topic = filters.topic || 'all';
  const exam = filters.exam || 'all';
  const course = filters.course || 'all';
  const kind = filters.kind || 'all';
  return questions.filter((question) =>
    (topic === 'all' || question.topic === topic)
    && (exam === 'all' || question.exam === exam)
    && (course === 'all' || question.course === course)
    && (kind === 'all' || question.kind === kind),
  );
}

/** Devuelve una copia aleatorizada, sin alterar el orden del banco original. */
export function shuffleQuestions(questions, random = Math.random) {
  const result = [...questions];
  for (let index = result.length - 1; index > 0; index -= 1) {
    const target = Math.floor(random() * (index + 1));
    [result[index], result[target]] = [result[target], result[index]];
  }
  return result;
}
