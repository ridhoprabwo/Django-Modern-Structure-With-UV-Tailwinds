import { defineConfig } from "vite";
import tailwindcss from "@tailwindcss/vite";
import { resolve } from "path";

export default defineConfig({
    plugins: [
        tailwindcss(), // Aktifkan plugin Tailwind CSS v4
    ],

    /*
     * base: '/static/' menyelaraskan path aset Vite dengan STATIC_URL Django.
     * Ini penting agar saat Vite dev server berjalan, Django tahu
     * harus mengambil aset dari mana.
     */
    base: "/static/",

    build: {
        // Arahkan hasil build ke folder static/dist/ milik Django
        outDir: resolve(__dirname, "static/dist"),
        emptyOutDir: true, // Bersihkan folder dist setiap kali build

        rollupOptions: {
            // Titik masuk: file JS utama yang mengimport semua aset
            input: resolve(__dirname, "assets/js/main.js"),

            output: {
                /*
                 * Nama file tanpa hash acak (misal: main.abc123.js → main.js).
                 * Ini mempermudah pemanggilan di template Django karena
                 * nama file selalu konsisten dan bisa dipanggil dengan {% static %}.
                 */
                entryFileNames: "js/[name].js",
                chunkFileNames: "js/[name].js",
                assetFileNames: "[ext]/[name].[ext]",
            },
        },
    },

    server: {
        host: "localhost",
        port: 5173,
        /*
         * cors: true wajib diaktifkan agar browser mengizinkan Django (port 8000)
         * memuat aset dari Vite dev server (port 5173) yang berbeda port.
         */
        cors: true,
    },
});
