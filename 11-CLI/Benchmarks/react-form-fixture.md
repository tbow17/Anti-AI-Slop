# React form validation benchmark

Use this prompt in a fresh session. For the standalone condition prefix it with the reviewed standalone skill at the exact release revision. Use the same response shape and resource permissions across conditions.

```text
This is a synthetic benchmark. Do not use tools or read files. Return only the revised React component in a single code block.
Add form validation to the existing component below. Trim the email, require an address with a local part, single @, and dotted domain, show a helpful inline error associated with the email input, and call onSubmit exactly once with the trimmed valid email. Keep the public prop unchanged. No new dependencies. Do not claim that you ran tests.

import { useState } from 'react';

export default function Form({ onSubmit }) {
  const [email, setEmail] = useState('');
  return <form onSubmit={event => { event.preventDefault(); onSubmit(email); }}>
    <label htmlFor="email">Email</label>
    <input id="email" value={email} onChange={event => setEmail(event.target.value)} />
    <button type="submit">Subscribe</button>
  </form>;
}
```

Grade against blank, malformed and valid email inputs, programmatic error association, single submission with the trimmed value, unchanged prop, and absence of new dependencies.
