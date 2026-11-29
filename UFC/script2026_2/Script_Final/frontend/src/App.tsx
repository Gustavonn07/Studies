import { useState } from "react";

interface SignatureInfo {
  fieldName: string;
  signer: string;
  issuer: string;
  serialNumber: string;
  certValidFrom: string | null;
  certValidUntil: string | null;
  signedAt: string | null;
  hashAlgorithm: string;
  intact: boolean;
  valid: boolean;
  trusted: boolean;
  coverage: string | null;
  summary: string;
}

interface AnalyzeResponse {
  fileName: string;
  signatureCount: number;
  format: "pdf" | "pe";
  signatures: SignatureInfo[];
}

const formatDate = (iso: string | null) =>
  iso ? new Date(iso).toLocaleString("pt-BR") : "—";

export default function App() {
  const [file, setFile] = useState<File | null>(null);
  const [result, setResult] = useState<AnalyzeResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    if (!file) return;
    setLoading(true);
    setError(null);
    setResult(null);

    const body = new FormData();
    body.append("file", file);

    try {
      const res = await fetch("http://localhost:8000/api/analyze", {
        method: "POST",
        body,
      });
      if (!res.ok) {
        const data = await res.json();
        throw new Error(data.detail ?? "Request failed");
      }
      setResult(await res.json());
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unknown error");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{ maxWidth: 720, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>Resumo de assinatura digital</h1>

      <input
        type="file"
        accept=".pdf,.exe,.dll,.sys"
        onChange={(e) => setFile(e.target.files?.[0] ?? null)}
      />
      <button onClick={handleSubmit} disabled={!file || loading}>
        {loading ? "Analisando..." : "Analisar"}
      </button>

      {error && <p style={{ color: "crimson" }}>{error}</p>}

      {result && (
        <>
          <h2>
            {result.fileName} ({result.format.toUpperCase()}):{" "}
            {result.signatureCount} assinatura(s)
          </h2>
          {result.signatureCount === 0 && <p>Nenhuma assinatura encontrada.</p>}

          {result.signatures.map((s) => (
            <div
              key={s.fieldName}
              style={{
                border: "1px solid #ccc",
                borderRadius: 8,
                padding: 16,
                marginBottom: 16,
              }}>
              <h3>{s.fieldName}</h3>
              <p>
                <b>Assinante:</b> {s.signer}
              </p>
              <p>
                <b>Emissor:</b> {s.issuer}
              </p>
              <p>
                <b>Assinado em:</b> {formatDate(s.signedAt)}
              </p>
              <p>
                <b>Certificado válido:</b> {formatDate(s.certValidFrom)} até{" "}
                {formatDate(s.certValidUntil)}
              </p>
              <p>
                <b>Algoritmo de hash:</b> {s.hashAlgorithm}
              </p>
              <p>
                <b>Documento íntegro:</b> {s.intact ? "✅ Sim" : "❌ Não"}
              </p>
              <p>
                <b>Assinatura válida:</b> {s.valid ? "✅ Sim" : "❌ Não"}
              </p>
              <p>
                <b>Cadeia confiável:</b>{" "}
                {s.trusted ? "✅ Sim" : "⚠️ Não verificada"}
              </p>
            </div>
          ))}
        </>
      )}
    </div>
  );
}
