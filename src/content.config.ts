import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// file path = URL path, matching the former alaut.github.io addresses
const pages = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/pages' }),
  schema: z.object({
    title: z.string(),
    kind: z.enum(['project', 'note', 'sub', 'yolo']),
    description: z.string().optional(),
    date: z.date().optional(),
    repo: z.string().optional(),
    parent: z.string().optional(),
  }),
});

export const collections = { pages };
