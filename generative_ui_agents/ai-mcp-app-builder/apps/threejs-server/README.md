# Example: Three.js App

![Screenshot](screenshot.png)

使用 Three.js 的交互式 3D 场景渲染器。演示流式代码预览和完整 MCP App 集成。

## 功能

- **Interactive 3D Rendering**：执行 JavaScript 代码来创建并动画化 Three.js 场景
- **Streaming Preview**：在代码编写过程中实时查看场景构建
- **Built-in Helpers**：预配置的 `OrbitControls`、后处理效果（bloom）和 render passes
- **Documentation Tool**：`learn_threejs` 按需提供 API 文档和代码示例

## 运行

1. 安装依赖：

   ```bash
   npm install
   ```

2. 构建并启动 server：

   ```bash
   npm run start:http  # for Streamable HTTP transport
   # OR
   npm run start:stdio  # for stdio transport
   ```

3. 使用 [`basic-host`](https://github.com/modelcontextprotocol/ext-apps/tree/main/examples/basic-host) 示例或其他兼容 MCP Apps 的 host 查看。

### Tool Input

要测试该示例，请将 [`test-input.json`](test-input.json) 的内容复制到 `basic-host` 中的工具输入字段。

测试输入会创建一个包含旋转立方体的简单场景：

```javascript
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(60, width / height, 0.1, 100);
camera.position.set(2, 2, 2);

const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setSize(width, height);
renderer.shadowMap.enabled = true;

const cube = new THREE.Mesh(
  new THREE.BoxGeometry(),
  new THREE.MeshStandardMaterial({ color: 0x00ff88 }),
);
cube.castShadow = true;
cube.position.y = 0.5;
scene.add(cube);

const floor = new THREE.Mesh(
  new THREE.PlaneGeometry(5, 5),
  new THREE.MeshStandardMaterial({ color: 0x222233 }),
);
floor.rotation.x = -Math.PI / 2;
floor.receiveShadow = true;
scene.add(floor);

const light = new THREE.DirectionalLight(0xffffff, 2);
light.position.set(3, 5, 3);
light.castShadow = true;
scene.add(light);
scene.add(new THREE.AmbientLight(0x404040));

function animate() {
  requestAnimationFrame(animate);
  cube.rotation.y += 0.01;
  renderer.render(scene, camera);
}
animate();
```

#### 可用的 Three.js Globals

编写自定义代码时，可以使用这些 globals：

```javascript
THREE; // Three.js library
canvas; // Pre-created canvas element
width; // Canvas width
height; // Canvas height
OrbitControls; // Camera controls
EffectComposer; // Post-processing composer
RenderPass; // Render pass
UnrealBloomPass; // Bloom effect
```

## 架构

### Server (`server.ts`)

暴露两个工具：

- `show_threejs_scene` - 从 JavaScript 代码渲染 3D 场景
- `learn_threejs` - 返回 Three.js APIs 的文档和代码示例

支持 Streamable HTTP 和 stdio transports。

### App (`src/threejs-app.tsx`)

React 组件会：

- 通过 MCP App SDK 接收工具输入
- 随着代码到达，显示来自 `toolInputsPartial.code` 的流式预览
- 完成后执行来自 `toolInputs.code` 的最终代码
- 渲染到预先创建且高度可配置的 canvas
