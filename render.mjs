// Regenerate the profile artwork with: node render.mjs > assets/thimley.svg
const { atan2, cos, hypot, PI, sin } = Math
const count = 530
const scale = 80
const pitch = 0.08
const roll = 0.27

// Rotate a trefoil in 3D, then compress its vertical axis for the wide frame.
function point(t) {
  const x = sin(t) + 2 * sin(2 * t)
  const y = cos(t) - 2 * cos(2 * t)
  const z = -1.14 * sin(3 * t)
  const v = y * cos(pitch) - z * sin(pitch)
  return [
    862 + scale * (x * cos(roll) - v * sin(roll)),
    177 + scale * (v * cos(roll) + x * sin(roll)) * 0.8,
    scale * (y * sin(pitch) + z * cos(pitch))
  ]
}

// A circular cross-section perpendicular to the tangent projects to an ellipse.
// Paint the rings from back to front, brightening the ones closest to the viewer.
function ring(t) {
  const [x, y, z] = point(t)
  const before = point(t - 0.001)
  const [dx, dy, dz] = point(t + 0.001).map((n, i) => n - before[i])
  const angle = atan2(dy, dx) * 180 / PI + 90
  const radius = 56 * Math.abs(dz) / hypot(dx, dy, dz)
  const depth = 0.5 + z / (4 * scale)
  const rgb = [Math.min(255, 125 + 260 * depth), 36 + 111 * depth, 3 + 65 * depth]
  const stroke = rgb.map(Math.round).join(',')
  const transform = `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${angle.toFixed(1)})`
  return {
    z,
    svg: `<ellipse transform="${transform}" rx="56" ry="${radius.toFixed(1)}" stroke="rgb(${stroke})"/>`
  }
}

const rings = Array.from({ length: count }, (_, i) => ring(2 * PI * i / count))
rings.sort((a, b) => a.z - b.z)

console.log(`<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="300" viewBox="0 0 1024 300">
<title>thimley</title>
<desc>A pixel wordmark beside an orange trefoil built from ${count} projected rings.</desc>
<style>
  @media (prefers-reduced-motion: no-preference) {
    #cursor { animation: blink 2s ease-in-out infinite; }
    @keyframes blink { 0%, 38%, 100% { opacity: 1; } 68% { opacity: .4; } }
  }
</style>
<defs>
  <pattern id="grid" width="24" height="24" x="8" y="6" patternUnits="userSpaceOnUse">
    <circle cx="12" cy="12" r="0.9" fill="#424246"/>
  </pattern>
</defs>
<rect width="1024" height="300" fill="#0c0c0d"/>
<rect width="1024" height="300" fill="url(#grid)"/>
<g fill="#0c0c0d" fill-opacity=".16" stroke-width="1.1">
${rings.map(r => r.svg).join('\n')}
</g>
<path stroke="#a1a1a1" stroke-width="1.4" d="M25 30h10m-5-5v10m964-10v10m-5-5h10M25 270h10m-5-5v10m964-10v10m-5-5h10"/>
<g transform="translate(72 103) scale(7.5)" fill="#f4f2eb" fill-rule="evenodd">
  <path d="M1 1h2v2h3v2H3v4h3v2H2v-1H1V5H0V3h1Z"/>
  <path transform="translate(7)" d="M0 0H2V3H6V4H7V11H5V5H2V11H0Z"/>
  <path transform="translate(15)" d="M1 0h2v2H1zM0 3h3v6h1v2H0V9h1V5H0Z"/>
  <path transform="translate(20)" d="M0 3H9V4H10V11H8V5H6V11H4V5H2V11H0Z"/>
  <path transform="translate(31)" d="M0 0h3v9h1v2H0V9h1V2H0Z"/>
  <path transform="translate(36)" d="M1 3h5v1h1v4H2v1h5v1H6v1H1v-1H0V4h1Zm1 2v1.4h3V5Z"/>
  <path transform="translate(44)" d="M0 3h2v6h3V3h2v10H6v1H0v-2h5v-1H1v-1H0Z"/>
  <path id="cursor" fill="#ff6322" d="M52 9h6v2h-6Z"/>
</g>
</svg>`)
