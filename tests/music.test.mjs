// The owner's own song from YouTube: only real YouTube video links are accepted, and existing music choices keep working.
import test from 'node:test'; import assert from 'node:assert/strict';
import { youtubeId, musicSection, resolveTrack, YOUTUBE_SONG_DESIGNS } from '../public/engine/music/library.js';
import { validateContent } from '../public/engine/schema.js';

test('youtubeId reads every common YouTube link and nothing else', () => {
  for (const u of ['https://www.youtube.com/watch?v=dQw4w9WgXcQ', 'https://youtu.be/dQw4w9WgXcQ?si=abc', 'https://m.youtube.com/watch?v=dQw4w9WgXcQ&t=30',
    'https://music.youtube.com/watch?v=dQw4w9WgXcQ', 'https://www.youtube.com/shorts/dQw4w9WgXcQ', 'https://youtube.com/embed/dQw4w9WgXcQ'])
    assert.equal(youtubeId(u), 'dQw4w9WgXcQ', u);
  for (const u of ['', 'http://www.youtube.com/watch?v=dQw4w9WgXcQ', 'https://evil.com/watch?v=dQw4w9WgXcQ', 'https://youtube.com.evil.com/watch?v=dQw4w9WgXcQ',
    'https://www.youtube.com/watch?v=<script>', 'javascript:alert(1)', 'https://user@youtube.com/watch?v=dQw4w9WgXcQ', 'not a link', null, 42])
    assert.equal(youtubeId(u), '', String(u));
});

YOUTUBE_SONG_DESIGNS.add('test-design-001');   // the switch-off keeps the code; these tests turn it on for a test design only
const schema = { sections: [musicSection('test-design-001')] };
test('the music section accepts a YouTube song and rejects other links', () => {
  const ok = validateContent(schema, { music: { enabled: true, track: 'youtube', youtube: 'https://youtu.be/dQw4w9WgXcQ' } });
  assert.deepEqual(ok.errors, []); assert.equal(ok.value.music.track, 'youtube'); assert.equal(ok.value.music.youtube, 'https://youtu.be/dQw4w9WgXcQ');
  const bad = validateContent(schema, { music: { track: 'youtube', youtube: 'https://example.com/song.mp3' } });
  assert.equal(bad.errors.length, 1); assert.match(bad.errors[0].message, /YouTube video link/);
});

test('existing invitations without the new field still validate unchanged', () => {
  const old = validateContent(schema, { music: { enabled: true, track: 'romantic-raag' } });
  assert.deepEqual(old.errors, []); assert.equal(old.value.music.track, 'romantic-raag'); assert.equal(old.value.music.youtube, '');
  assert.equal(resolveTrack({ occasion: 'wedding' }, { music: { track: 'youtube' } }), 'romantic-raag');   // file fallback if a link is ever missing
});

test('no design offers the YouTube song while it is switched off', () => {
  const other = { sections: [musicSection('ivory-floral-wedding-001')] };
  assert.ok(!other.sections[0].fields.some(f => f.key === 'youtube'));
  assert.ok(!other.sections[0].fields.find(f => f.key === 'track').options.some(([v]) => v === 'youtube'));
  const r = validateContent(other, { music: { track: 'youtube', youtube: 'https://youtu.be/dQw4w9WgXcQ' } });
  assert.equal(r.errors.length, 1); assert.notEqual(r.value.music.track, 'youtube');   // the server refuses it for other designs
});

test('Nyota Wedding plays its own music; other weddings keep theirs, and a family can still choose', async () => {
  const cfg = (await import('../public/engine/templates/rajwada-wedding-001/config.js')).default;
  assert.equal(resolveTrack(cfg, {}), 'shubh-milan'); assert.equal(resolveTrack(cfg, { music: { track: 'romantic-raag' } }), 'romantic-raag');
  assert.equal(resolveTrack({ occasion: 'wedding' }, {}), 'romantic-raag');
  const { existsSync } = await import('node:fs'), { tracks, trackFiles } = await import('../public/engine/music/library.js');
  for (const id of Object.keys(tracks)) for (const f of Object.values(trackFiles(id))) assert.ok(existsSync(new URL('../public' + f, import.meta.url)), f);
});
