import "./App.css";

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
    <main className="container">
      <header className="header">
        <span className="subtitle">SIGNATURE ANALYZER</span>
        <h1>Resumo de assinatura digital</h1>
        <p>Analise certificados e valide assinaturas de arquivos PDF e PE.</p>
      </header>

      <section className="upload-section">
        <label htmlFor="file-upload" className="file-label">
          Selecionar arquivo
        </label>

        <input
          id="file-upload"
          type="file"
          accept=".pdf,.exe,.dll,.sys"
          onChange={(e) => setFile(e.target.files?.[0] ?? null)}
        />

        <div className="upload-actions">
          <span className="file-name">
            {file ? file.name : "Nenhum arquivo selecionado"}
          </span>

          <button onClick={handleSubmit} disabled={!file || loading}>
            {loading ? "Analisando..." : "Analisar arquivo"}
          </button>
        </div>
      </section>

      {error && <div className="error-message">{error}</div>}

      {result && (
        <section className="results">
          <div className="results-header">
            <div>
              <span className="subtitle">RESULTADO DA ANÁLISE</span>
              <h2>{result.fileName}</h2>
            </div>

            <span className="format-badge">{result.format.toUpperCase()}</span>
          </div>

          <div className="summary">
            <div className="summary-item">
              <span>Assinaturas encontradas</span>
              <strong>{result.signatureCount}</strong>
            </div>
          </div>

          {result.signatureCount === 0 && (
            <div className="empty-state">
              <h3>Nenhuma assinatura encontrada</h3>
              <p>O arquivo não possui assinaturas digitais identificáveis.</p>
            </div>
          )}

          <div className="signature-list">
            {result.signatures.map((s) => (
              <article className="signature-card" key={s.fieldName}>
                <div className="card-header">
                  <h3>{s.fieldName}</h3>
                  <span className={s.valid ? "status valid" : "status invalid"}>
                    {s.valid ? "Válida" : "Inválida"}
                  </span>
                </div>

                <div className="info-grid">
                  <div className="info-item">
                    <span>Assinante</span>
                    <strong>{s.signer}</strong>
                  </div>

                  <div className="info-item">
                    <span>Emissor</span>
                    <strong>{s.issuer}</strong>
                  </div>

                  <div className="info-item">
                    <span>Número de série</span>
                    <strong>{s.serialNumber}</strong>
                  </div>

                  <div className="info-item">
                    <span>Assinado em</span>
                    <strong>{formatDate(s.signedAt)}</strong>
                  </div>

                  <div className="info-item">
                    <span>Início da validade</span>
                    <strong>{formatDate(s.certValidFrom)}</strong>
                  </div>

                  <div className="info-item">
                    <span>Fim da validade</span>
                    <strong>{formatDate(s.certValidUntil)}</strong>
                  </div>

                  <div className="info-item">
                    <span>Algoritmo de hash</span>
                    <strong>{s.hashAlgorithm}</strong>
                  </div>
                </div>

                <div className="validation-section">
                  <h4>Verificações</h4>

                  <div className="validation-list">
                    <div className="validation-item">
                      <span>Integridade do documento</span>
                      <span
                        className={
                          s.intact ? "status valid" : "status invalid"
                        }>
                        {s.intact ? "Íntegro" : "Comprometido"}
                      </span>
                    </div>

                    <div className="validation-item">
                      <span>Validade da assinatura</span>
                      <span
                        className={s.valid ? "status valid" : "status invalid"}>
                        {s.valid ? "Válida" : "Inválida"}
                      </span>
                    </div>

                    <div className="validation-item">
                      <span>Confiança da cadeia</span>
                      <span
                        className={
                          s.trusted ? "status valid" : "status warning"
                        }>
                        {s.trusted ? "Confiável" : "Não confiável"}
                      </span>
                    </div>
                  </div>
                </div>

                <div className="signature-summary">
                  <span>Resumo</span>
                  <p>{s.summary}</p>
                </div>
              </article>
            ))}
          </div>
        </section>
      )}
    </main>
  );
}
