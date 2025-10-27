"use client";

import { useRef, useState } from "react";

export type PipelineCommand = {
  action: string;
  data: Record<string, unknown>;
};

export type Asset = {
  id: number;
  project_id: number;
  original_name: string;
  stored_name: string;
  stored_path: string;
  mime_type?: string | null;
  size_bytes?: number | null;
  created_at: string;
  pipeline_command?: PipelineCommand | null;
};

type UploadPanelProps = {
  projectId: number | null;
  assets: Asset[];
  onUploadComplete: (asset: Asset) => void;
  agentApiBase: string;
};

const formatSize = (size?: number | null) => {
  if (!size) {
    return "-";
  }
  if (size < 1024) return `${size} B`;
  if (size < 1024 * 1024) return `${(size / 1024).toFixed(1)} KB`;
  return `${(size / (1024 * 1024)).toFixed(2)} MB`;
};

export default function UploadPanel({ projectId, assets, onUploadComplete, agentApiBase }: UploadPanelProps) {
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleFileSelect = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file || !projectId) {
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setIsUploading(true);
      setError(null);
      const response = await fetch(`${agentApiBase}/projects/${projectId}/assets`, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        const detail = await response.json().catch(() => null);
        throw new Error(detail?.detail ?? "Falha no upload do arquivo.");
      }

      const json = (await response.json()) as Asset;
      onUploadComplete(json);
      if (inputRef.current) {
        inputRef.current.value = "";
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Nao foi possivel enviar o arquivo.");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <aside className="flex h-full w-full flex-col border-r border-slate-200 bg-white">
      <div className="border-b border-slate-200 px-5 py-4">
        <h2 className="text-lg font-semibold text-slate-900">Uploads</h2>
        <p className="text-xs text-slate-500">
          Envie videos, audios ou documentos para o projeto selecionado.
        </p>
      </div>

      <div className="flex-1 space-y-4 overflow-y-auto px-5 py-4">
        <div className="rounded-xl border border-dashed border-slate-300 bg-slate-50 p-6 text-center">
          <p className="text-sm text-slate-600">
            {projectId
              ? "Selecione um arquivo para enviar."
              : "Selecione um projeto para habilitar o envio de arquivos."}
          </p>
          <div className="mt-4">
            <input
              ref={inputRef}
              type="file"
              className="hidden"
              disabled={!projectId || isUploading}
              onChange={handleFileSelect}
            />
            <button
              onClick={() => inputRef.current?.click()}
              disabled={!projectId || isUploading}
              className="rounded-lg bg-indigo-600 px-4 py-2 text-sm font-medium text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {isUploading ? "Enviando..." : "Escolher arquivo"}
            </button>
          </div>
        </div>

        {error && <p className="text-xs text-red-600">{error}</p>}

        <div>
          <h3 className="mb-2 text-sm font-semibold text-slate-700">Arquivos do projeto</h3>
          {projectId ? (
            assets.length === 0 ? (
              <p className="text-xs text-slate-500">Nenhum arquivo enviado ainda.</p>
            ) : (
              <ul className="space-y-2">
                {assets.map((asset) => (
                  <li
                    key={asset.id}
                    className="rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm text-slate-700"
                  >
                    <p className="font-medium">{asset.original_name}</p>
                    <p className="text-xs text-slate-500">
                      {(asset.mime_type ?? "tipo desconhecido") + " - " + formatSize(asset.size_bytes)}
                    </p>
                  </li>
                ))}
              </ul>
            )
          ) : (
            <p className="text-xs text-slate-500">Selecione um projeto para ver os arquivos.</p>
          )}
        </div>
      </div>
    </aside>
  );
}


