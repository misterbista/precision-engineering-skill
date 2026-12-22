function display(c, units) {
  return units === 'F' ? (c * 9 / 5 + 32) + '°F' : c + '°C';
}

export function makeReader(source) {
  const pending = new Map();
  return async function read(station, day, units) {
    const key = station + ':' + day;
    if (!pending.has(key)) {
      const job = source(station, day).then(c => display(c, units));
      pending.set(key, job);
      job.finally(() => pending.delete(key));
    }
    return pending.get(key);
  };
}
