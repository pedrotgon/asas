import type { PipelineCommand } from "./UploadPanel";

type ConfirmationCardProps = {
  command: PipelineCommand;
  onConfirm: () => Promise<void> | void;
  onCancel: () => void;
  isProcessing: boolean;
  error?: string | null;
};

const formatMinutes = (minutes?: unknown) => {
  if (typeof minutes !== "number") {
    return "-";
  }
  return `${minutes.toFixed(1)} min`;
};

const formatDuration = (seconds?: unknown) => {
  if (typeof seconds !== "number") {
    return "-";
  }
  const mins = Math.floor(seconds / 60);
  const secs = Math.round(seconds % 60);
  return `${mins}m ${secs}s`;
};

export default function ConfirmationCard({ command, onConfirm, onCancel, isProcessing, error }: ConfirmationCardProps) {
  const analysis = (command.data?.analysis as Record<string, unknown>) ?? {};
  const fileName = (command.data?.file_name as string) ?? "Arquivo selecionado";

  return (
    <div className="w-full rounded-2xl border border-indigo-200 bg-white p-5 shadow-xl">
      <div className="mb-4">
        <h3 className="text-sm font-semibold text-indigo-600 uppercase tracking-wide">Confirmar transcricao</h3>
        <p className="text-lg font-semibold text-slate-900">{fileName}</p>
        <p className="text-xs text-slate-500">
          Revise os detalhes abaixo e confirme para iniciar a transcricao com o Sussu.
        </p>
      </div>

      <dl className="grid grid-cols-2 gap-3 text-sm">
        <div className="rounded-lg bg-slate-50 p-3">
          <dt className="text-xs uppercase text-slate-500">Duracao estimada</dt>
          <dd className="text-slate-900">{formatDuration(analysis.duration_seconds)}</dd>
        </div>
        <div className="rounded-lg bg-slate-50 p-3">
          <dt className="text-xs uppercase text-slate-500">Tempo de processamento</dt>
          <dd className="text-slate-900">{formatMinutes(analysis.estimated_transcription_minutes)}</dd>
        </div>
        <div className="rounded-lg bg-slate-50 p-3">
          <dt className="text-xs uppercase text-slate-500">Codec de video</dt>
          <dd className="text-slate-900">{(analysis.video_codec as string) ?? "-"}</dd>
        </div>
        <div className="rounded-lg bg-slate-50 p-3">
          <dt className="text-xs uppercase text-slate-500">Codec de audio</dt>
          <dd className="text-slate-900">{(analysis.audio_codec as string) ?? "-"}</dd>
        </div>
      </dl>

      {error ? <p className="mt-4 text-xs text-red-600">{error}</p> : null}

      <div className="mt-5 flex gap-3">
        <button
          onClick={onCancel}
          className="flex-1 rounded-lg border border-slate-300 px-4 py-2 text-sm font-medium text-slate-600 transition hover:border-slate-400 hover:text-slate-700"
          disabled={isProcessing}
        >
          Cancelar
        </button>
        <button
          onClick={() => void onConfirm()}
          disabled={isProcessing}
          className="flex-1 rounded-lg bg-indigo-600 px-4 py-2 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-70"
        >
          {isProcessing ? "Processando..." : "Confirmar transcricao"}
        </button>
      </div>
    </div>
  );
}


