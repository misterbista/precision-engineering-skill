import { makeReader } from './readings.mjs';

export function makeBoard(source) {
  const read = makeReader(source);
  return function refresh(channels) {
    return Promise.all(channels.map(({ station, day, units }) =>
      read(station, day, units)));
  };
}
