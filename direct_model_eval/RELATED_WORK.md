# Related work: CAMEL-AI

- **Loong: Synthesize Long CoTs at Scale through Verifiers**
  - https://www.camel-ai.org/blogs/project-loong-synthetic-data-at-scale-through-verifiers
  - https://arxiv.org/abs/2509.03059
  - Seed data → synthetic questions/answers → target agent → domain verifier → RL environment.
- **Distilling Mathematical Reasoning Data from DeepSeek R1 with CAMEL-AI**
  - https://www.camel-ai.org/blogs/distilling-math-reasoning-data-camel-ai
  - STaRPipeline iterative improvement of existing math problems into long-CoT datasets.
- **Finding the Scaling Laws of Agents / CAMEL Framework**
  - https://www.camel-ai.org/blogs/mission-at-camel-ai-org-finding-the-scaling-laws-of-agents
  - https://arxiv.org/abs/2612.18082
  - Scaling dimensions: number of agents, environments, and evolution.

These works provide infrastructure and synthetic-data precedents. They do not establish that our authoring → solving → feedback → revision loop is positive; that remains an experimental question.
