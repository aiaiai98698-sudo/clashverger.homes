/// <reference types="vite/client" />
declare const process: {
  env: Record<string, string | undefined>;
};

declare module '*.vue' {
  import type { DefineComponent } from 'vue';
  const component: DefineComponent<{}, {}, any>;
  export default component;
}
