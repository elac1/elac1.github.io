# Mechanical arm article illustrations

Article: `src/content/posts/robot-arm-ik-moveit/index.md`.

Six original teaching diagrams. All figures have editable SVG sources and delivered WebP files. They do not depict hardware experiments or a MoveIt simulation run.

The collision figure uses a two-link planar model (165 and 140 arbitrary units), a circle at (130, 190) with radius 27, and link clearance 9. Direct interpolation from (5°, 120°) to (100°, −70°) collides; a 5° grid A* search found a detour via (45°, 70°). Simplification checks intermediate states. This example only checks the two segments against the circle; it does not model a complete robot, self-collision or hardware limits. IK figure preserves identical link lengths, tool position and orientation across two configurations.

Regenerate SVG and geometry metadata from the repository root:

```bash
python3 docs/projects/robot-arm-blog/generate_figures.py
```

WebP generation uses the project's Sharp dependency at width 1600 and quality 90. The figures use the system Noto Sans CJK SC font.

Primary references are linked as footnotes in the article. Content and visuals focus on the conceptual chain rather than distro-specific APIs.
