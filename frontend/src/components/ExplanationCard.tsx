interface ExplanationCardProps {
  text: string;
}

export default function ExplanationCard({ text }: ExplanationCardProps) {
  return (
    <div className="mt-1 text-gray-200 leading-relaxed whitespace-pre-wrap">
      {text}
    </div>
  );
}
