import Link from "next/link";
import { JOURNEY_COLUMN } from "@/features/layout/styles";
import { siteConfig } from "@/lib/config/site";

const links: { href: string; label: string }[] = [
  { href: "/legal/terms", label: "Terms" },
  { href: "/legal/privacy", label: "Privacy" },
  { href: "/legal/refund", label: "Cancellation" },
  { href: "/contact", label: "Contact" },
];

/** ProgrammerNeeds' own badge snippet for our listing (spec 051). */
const BADGE = {
  href: "https://programmerneeds.com/tools/plainspoke?utm_source=maker-site&utm_medium=badge&utm_campaign=plainspoke",
  src: "https://programmerneeds.com/api/badge/plainspoke?v=10",
  alt: "Find Plainspoke on ProgrammerNeeds",
  width: 220,
  height: 54,
} as const;

export function OfferFooter() {
  return (
    <footer className="relative z-10 border-t border-border/10">
      <div className={`${JOURNEY_COLUMN} flex flex-col gap-4 py-8 text-base text-muted-foreground desk:flex-row desk:items-center desk:justify-between`}>
        <p>
          © {new Date().getFullYear()} {siteConfig.sellerName ?? siteConfig.name}. Made in {siteConfig.sellerLocation}.
        </p>
        <div className="flex flex-col gap-4 desk:flex-row desk:items-center desk:gap-6">
          <nav className="flex flex-wrap gap-x-4">
            {links.map((link) => (
              <Link key={link.href} href={link.href} className="inline-flex min-h-[44px] items-center hover:text-foreground">
                {link.label}
              </Link>
            ))}
          </nav>
          <a href={BADGE.href} target="_blank" rel="noopener" className="inline-flex w-fit">
            {/* The badge is drawn by ProgrammerNeeds; next/image would only proxy it. */}
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={BADGE.src} alt={BADGE.alt} width={BADGE.width} height={BADGE.height} />
          </a>
        </div>
      </div>
    </footer>
  );
}
