import React from 'react';
export function Card({children,className='',...props}){return <section className={'office-card '+className} {...props}>{children}</section>}
export function Button({children,type='button',...props}){return <button type={type} className="office-button" {...props}>{children}</button>}
export function Status({online,children}){return <span className="office-status" role="status" data-online={Boolean(online)}>{children}</span>}
