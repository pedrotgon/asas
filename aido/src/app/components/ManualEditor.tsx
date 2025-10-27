"use client";

type ManualEditorProps = {
  value: string;
  onChange: (value: string) => void;
  disabled?: boolean;
};

export default function ManualEditor({ value, onChange, disabled = false }: ManualEditorProps) {
  return (
    <textarea
      className="h-60 w-full resize-none rounded-lg border border-slate-200 p-4 text-sm focus:border-indigo-500 focus:outline-none disabled:cursor-not-allowed disabled:opacity-60"
      value={value}
      onChange={(event) => onChange(event.target.value)}
      disabled={disabled}
      placeholder="Escreva o manual aqui..."
    />
  );
}
