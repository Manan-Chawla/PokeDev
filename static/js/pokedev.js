const revealItems = document.querySelectorAll(".reveal");
const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) entry.target.classList.add("is-visible");
  });
}, { threshold: 0.14 });
revealItems.forEach((item) => observer.observe(item));

document.querySelectorAll(".tilt-card").forEach((card) => {
  card.addEventListener("pointermove", (event) => {
    const rect = card.getBoundingClientRect();
    const x = ((event.clientX - rect.left) / rect.width - 0.5) * 14;
    const y = ((event.clientY - rect.top) / rect.height - 0.5) * -14;
    card.style.transform = `perspective(900px) rotateY(${x}deg) rotateX(${y}deg) translateY(-6px)`;
  });
  card.addEventListener("pointerleave", () => {
    card.style.transform = "";
  });
});

const heroCanvas = document.getElementById("hero-canvas");
if (heroCanvas && window.THREE) {
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(60, 1, 0.1, 1000);
  const renderer = new THREE.WebGLRenderer({ canvas: heroCanvas, alpha: true, antialias: true });
  const group = new THREE.Group();
  const geometry = new THREE.IcosahedronGeometry(0.22, 0);
  const blue = new THREE.MeshBasicMaterial({ color: 0x2563eb, wireframe: true });
  const yellow = new THREE.MeshBasicMaterial({ color: 0xfacc15, wireframe: true });

  for (let i = 0; i < 46; i += 1) {
    const mesh = new THREE.Mesh(geometry, i % 2 ? blue : yellow);
    mesh.position.set((Math.random() - 0.5) * 13, (Math.random() - 0.5) * 7, (Math.random() - 0.5) * 8);
    mesh.userData.speed = 0.002 + Math.random() * 0.006;
    group.add(mesh);
  }
  scene.add(group);
  camera.position.z = 6;

  const resize = () => {
    const rect = heroCanvas.getBoundingClientRect();
    renderer.setSize(rect.width, rect.height, false);
    camera.aspect = rect.width / Math.max(rect.height, 1);
    camera.updateProjectionMatrix();
  };
  window.addEventListener("resize", resize);
  resize();

  const animate = () => {
    group.rotation.y += 0.0018;
    group.children.forEach((mesh) => {
      mesh.rotation.x += mesh.userData.speed;
      mesh.rotation.y += mesh.userData.speed * 0.7;
    });
    renderer.render(scene, camera);
    requestAnimationFrame(animate);
  };
  animate();
}
