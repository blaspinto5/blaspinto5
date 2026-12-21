# Blas Pinto

**Software developer · Automation, AI integrations & real-time simulation**

Santiago, Chile · English & Spanish · [LinkedIn](https://www.linkedin.com/in/blaspintoc/)

I build tools that connect AI assistants to local files and APIs. I also build game worlds inspired by Chile, where I get to ask questions like this one.

> **If you build a wall and then tear it down, how much space should it take in your save file?**

In my C++ prototype, the answer is **zero extra bytes**. The world already knows what was there before you built it.

## What a world needs to remember

[VADO Construcción](https://github.com/blaspinto5/vado-construccion) generates terrain from a seed. The save file records only the blocks that differ from that terrain. Restore a block and its entry disappears.

| Player action | Edits stored |
| --- | ---: |
| Build two 3 × 3 walls | 18 |
| Dig out one block of soil | 19 |
| Fill the hole | 18 |
| Take down one wall | 9 |

There’s a second problem. What happens if the next save you load is incomplete? The [loader](https://github.com/blaspinto5/vado-construccion/blob/main/Build.hpp) validates the incoming edits before replacing the current world. The [tests](https://github.com/blaspinto5/vado-construccion/blob/main/tests.cpp) check that a failed load leaves the player's work intact.

<details>
<summary><strong>Run the 28 C++20 checks</strong></summary>

From a fresh clone of VADO Construcción, run these commands with GCC. The last command writes a test save, so use a new filename.

```sh
g++ -std=c++20 -O2 -DNDEBUG tests.cpp -o checks
./checks profile-test.save
```

Expected output is `28 checks OK`. Run `./checks` without a path for the 26 in-memory checks.

</details>

## How I approach performance

In [VADO Impacto](https://github.com/blaspinto5/motor-multiplataforma/blob/main/IMPACTO.md), a shield hit can knock one soldier into another. I wanted to keep those interactions while reducing the work needed to prepare a crowd for rendering.

With **72 soldiers**, CPU time in `actor()` dropped from **50.73 ms to 5.13 ms** in the documented comparison. Impacto reuses geometry and also changes animation and detail levels, so the measurement reflects all three changes together.

The [Node benchmark](https://github.com/blaspinto5/motor-multiplataforma/blob/main/verificar-impacto.cjs) simulates WebGL. My next experiment is to keep the meshes identical and compare CPU preparation with GPU instancing on real devices.

## More projects

**[Claude Work MCP](https://github.com/blaspinto5/claude-work-mcp) · TypeScript**

I built a local server that lets Claude Code search a workspace, share handoff notes and call configured APIs. File writes and command execution have separate permissions. The [smoke test](https://github.com/blaspinto5/claude-work-mcp/blob/main/src/smoke-test.ts) connects a client and checks that all nine expected tools are available.

**[N1G Scraper](https://github.com/blaspinto5/proyectzero) · Python, Scrapy & Playwright**

I collect product names, prices, stock and images across an online catalog so the data can be analyzed together.

**[Los Sellos del Vado](https://github.com/blaspinto5/los-sellos-del-vado) · JavaScript, Canvas & Web Audio**

I built a real-time strategy game around a race to bring two seals home. Players must decide when to defend a village and when to risk moving their army.

---

**Open to remote work** in automation, backend development and AI integrations. [Get in touch on LinkedIn](https://www.linkedin.com/in/blaspintoc/).

<details>
<summary>More public repositories</summary>

[Browse all my public repositories](https://github.com/blaspinto5?tab=repositories)

<!-- PROJECT_INDEX_START -->
<table>
<thead><tr><th>Project</th><th>Last push (UTC)</th><th>Description</th></tr></thead>
<tbody>
<tr><td><a href="https://github.com/blaspinto5/motor-multiplataforma">motor-multiplataforma</a></td><td>2026-12-20</td><td>Diseño de un motor de videojuegos 2D y 3D de propósito general. Arquitectura, animación, objetivos para PC, móviles y consolas y pruebas de continuidad.</td></tr>
<tr><td><a href="https://github.com/blaspinto5/vado-construccion">vado-construccion</a></td><td>2026-12-20</td><td>Prototipo local de construcción voxel en C++20 con colocación por lotes, rotación, persistencia diferencial y pruebas.</td></tr>
<tr><td><a href="https://github.com/blaspinto5/los-sellos-del-vado">los-sellos-del-vado</a></td><td>2026-12-20</td><td>Juego de estrategia medieval en tiempo real con combate individual, proyectiles físicos y música adaptativa. JavaScript, Canvas 2D y Web Audio.</td></tr>
<tr><td><a href="https://github.com/blaspinto5/PRO202-Sumativa-Semana9-SQL">PRO202-Sumativa-Semana9-SQL</a></td><td>2026-10-09</td><td>Actividad académica PRO202 semana 9: inventario en SQL Server, informe y evidencias. Blas Pinto, AIEP.</td></tr>
<tr><td><a href="https://github.com/blaspinto5/PRO205-ENE">PRO205-ENE</a></td><td>2026-10-08</td><td>Proyecto PRO205 ENE: Huellitas, Tecnobox y Códice; código, UML, pruebas y entregables.</td></tr>
<tr><td><a href="https://github.com/blaspinto5/blasmcp">blasmcp</a></td><td>2026-07-11</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/claude-work-mcp">claude-work-mcp</a></td><td>2026-07-10</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/collabpagfront">collabpagfront</a></td><td>2026-02-20</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/trading_phantom">trading_phantom</a></td><td>2026-02-02</td><td>PLATAFOMRA INTEGRAL CON IA </td></tr>
<tr><td><a href="https://github.com/blaspinto5/proyectzero">proyectzero</a></td><td>2026-02-02</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/after_s1">after_s1</a></td><td>2025-09-11</td><td>Proyectos independientes, control de versiones continua</td></tr>
<tr><td><a href="https://github.com/blaspinto5/portafolio_escalable">portafolio_escalable</a></td><td>2025-09-02</td><td>Proyecto en constante desarrollol y expansion.</td></tr>
<tr><td><a href="https://github.com/blaspinto5/portafolio">portafolio</a></td><td>2024-12-23</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/clase12_12_24">clase12_12_24</a></td><td>2024-12-20</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/clase11_12_24">clase11_12_24</a></td><td>2024-12-20</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/tarea_nuevos_bloques">tarea_nuevos_bloques</a></td><td>2024-12-20</td><td>—</td></tr>
<tr><td><a href="https://github.com/blaspinto5/Pre-Bootcamp-P-blico">Pre-Bootcamp-P-blico</a></td><td>2024-12-03</td><td>—</td></tr>
</tbody>
</table>
<!-- PROJECT_INDEX_END -->

</details>
