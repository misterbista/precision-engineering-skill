function display(c, units) {
  return units === 'F' ? (c * 9 / 5 + 32) + '°F' : c + '°C';
}

export function makeReader(source) {
  const pending = new Map();
  return async function read(station, day, units) {
    const key = station + ':' + day + ':' + units;
    if (!pending.has(key)) {
      const job = source(station, day).finally(() => pending.delete(key));
      pending.set(key, job);
    }
    return display(await pending.get(key), units);
  };
}
