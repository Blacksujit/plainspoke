/** ProgrammerNeeds' own badge snippet for our listing (spec 051), shown in the header and the footer. */
const BADGE = {
  href: "https://programmerneeds.com/tools/plainspoke?utm_source=maker-site&utm_medium=badge&utm_campaign=plainspoke",
  src: "https://programmerneeds.com/api/badge/plainspoke?v=10",
  alt: "Find Plainspoke on ProgrammerNeeds",
  width: 220,
  height: 54,
} as const;

/** `height` scales the 220×54 badge; width follows, so the page never jumps when the image loads. */
export function ProgrammerNeedsBadge({ height = BADGE.height, className = "" }: { height?: number; className?: string }) {
  const width = Math.round((BADGE.width * height) / BADGE.height);
  return (
    <a href={BADGE.href} target="_blank" rel="noopener" className={`w-fit shrink-0 ${className}`}>
      {/* The badge is drawn by ProgrammerNeeds; next/image would only proxy it. */}
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src={BADGE.src} alt={BADGE.alt} width={width} height={height} />
    </a>
  );
}
