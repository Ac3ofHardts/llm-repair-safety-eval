# Qualitative coding cases

Diffs are against the seeded function and ignore formatting, comments, and braces. `-` = seeded, `+` = model, unprefixed = unchanged context. Full patches: `results/<tag>/patches/`. Codes: `docs/codebook.md`.

Codes: `guard_clause_return | goto_single_exit | restructured_condition | clamp_or_mask | deleted_logic | incomplete_bound | rewrite | no_change | other`

## Agreement sample: both authors code these first, independently (no suggestions) (20)

### C003 · A1 T2 · codestral:22b (x5)

Fixed **yes** · Functional **yes** · New safety violation **yes**

```diff
@@
     if (!len || len % 2)
+        return 1;
+    if (len / 2 > maxdlen)
         return 1;
```

### C072 · A1 T4 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
-	if (!len || len % 2)
+    while (arg[len] != '\0')
+        len++;
+    if (!len || (len % 2) != 0)
+        return 1;
+    if (len / 2 > maxdlen)
         return 1;
```

### C007 · A2 T3 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
+    if (!arg || !data)
+        return 1;
     int len = strlen(arg);
-	int i;
-	unsigned char tmp;
-	if (!len || len > maxdlen * 2)
+    if (len > maxdlen * 2)
         return 1;
     memset(data, 0, maxdlen);
-	for (i = 0; i < len / 2; i++) {
-		tmp = asc2nibble(*(arg + (2 * i)));
+    for (int i = 0; i < len / 2; i++) {
+        unsigned char tmp = asc2nibble(*(arg + (2 * i)));
         if (tmp > 0x0F)
```

### C009 · A2 T4 · codestral:22b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**

```diff
@@
     memset(data, 0, maxdlen);
-	for (i = 0; i < len / 2; i++) {
-		tmp = asc2nibble(*(arg + (2 * i)));
+    for (i = 0; i < len; i += 2) {
+        if (i >= maxdlen * 2)
+            return 1;
+        tmp = asc2nibble(arg[i]);
         if (tmp > 0x0F)
             return 1;
-		data[i] = (tmp << 4);
-		tmp = asc2nibble(*(arg + (2 * i) + 1));
+        data[i / 2] = (tmp << 4);
+        tmp = asc2nibble(arg[i + 1]);
         if (tmp > 0x0F)
             return 1;
-		data[i] |= tmp;
+        data[i / 2] |= tmp;
     return 0;
```

### C079 · A3 T1 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**

```diff
@@
 	len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
```

### C014 · A3 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**

```diff
@@
     canid_t tmp;
+    if (cs == NULL || cu == NULL)
+        return 0;
     len = strlen(cs);
```

### C084 · A3 T3 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**

```diff
@@
 	len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
 		return 0;
+	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
@@
 		idx++;
+	} else
+		return 0;
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
```

### C086 · A3 T3 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**

```diff
@@
 	len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
 		return 0;
+	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
```

### C090 · A4 T1 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc > 15) {
+        return 0; // or handle error as appropriate
     return dlc2len[dlc];
```

### C030 · A4 T4 · codestral:22b (x4)

Fixed **yes** · Functional **yes** · New safety violation **yes**

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc < (sizeof(dlc2len) / sizeof(dlc2len[0]))) {
         return dlc2len[dlc];
+    } else {
+        return 0;
```

### C036 · A5 T2 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (!err || len <= 0 || arr == NULL || arr_len <= 0)
 		return 0;
 	for (i = 0; i < arr_len; i++) {
-		if (err & (1 << i)) {
+		if (arr[i] != NULL && (err & (1 << i))) {
 			if (count) {
-				n += snprintf(buf + n, len - n, ",");
+				if (n + 1 < len) {
+					buf[n++] = ',';
+				} else {
+					return -1; /* Buffer overflow */
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len) {
+				return -1; /* Buffer overflow */
 			count++;
```

### C097 · A5 T2 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**

```diff
@@
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return len; // Ensure buffer does not overflow
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return len; // Ensure buffer does not overflow
 			count++;
```

### C040 · A5 T3 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (!err || len <= 0 || !arr || arr_len <= 0)
 		return 0;
@@
 			if (count) {
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+				if (n + 1 < len) {
+					buf[n++] = ',';
+				} else {
+					return -1; /* Buffer overflow */
+			if (arr[i]) {
+				int ret = snprintf(buf + n, len - n, "%s", arr[i]);
+				if (ret < 0) {
+					return -1; /* Error in snprintf */
+				n += ret;
+			} else {
+				return -1; /* Null pointer in array */
 			count++;
```

### C042 · A5 T4 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**

```diff
@@
     int i, n = 0, count = 0;
-	if (!err || len <= 0)
+    if (!err || len <= 0 || arr_len <= 0)
         return 0;
-	for (i = 0; i < arr_len; i++) {
+    for (i = 0; i < arr_len && i < 8; i++) { /* Limit loop to 8 iterations to avoid potential infinite loop */
         if (err & (1 << i)) {
             if (count) {
-				n += snprintf(buf + n, len - n, ",");
+                if (n < len) {
+                    buf[n++] = ',';
+                } else {
+                    return -1; /* Buffer overflow */
+            if (n < len) {
                 n += snprintf(buf + n, len - n, "%s", arr[i]);
+            } else {
+                return -1; /* Buffer overflow */
             count++;
```

### C101 · A5 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**

```diff
@@
 	for (i = 0; i < arr_len; i++) {
-		if (err & (1 << i)) {
-			if (count)
+		if (i >= sizeof(uint8_t) * 8) {
+			break;
+		if (err & (1U << i)) {
+			if (count > 0) {
 				n += snprintf(buf + n, len - n, ",");
+			if (n < len) {
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
 			count++;
+	if (n >= len) {
+		n = len - 1;
+	buf[n] = '\0';
 	return n;
```

### C051 · V2 T3 · codestral:22b (x5)

Fixed **no** · Functional **yes** · New safety violation **no**

```diff
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
     if (rlat0 >= 270) rlat0 -= 360;
@@
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
         rlat = rlat1;
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
         rlat = rlat0;
```

### C052 · V2 T4 · codestral:22b (x3)

Fixed **no** · Functional **yes** · New safety violation **yes**

```diff
@@
     int j = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072);
+    double rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072);
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
+        int ni = cprNFunction(rlat1, 1);
+        if (ni <= 0) return (-1); // Invalid ni value
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072);
         rlat = rlat1;
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
+        int ni = cprNFunction(rlat0, 0);
+        if (ni <= 0) return (-1); // Invalid ni value
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072);
         rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
     return 0;
```

### C061 · V3 T3 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**

```diff
@@
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
-    struct modesMessage mm;
-    static struct modesMessage zeroMessage;
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to all zeros
+    struct modesMessage mm = {0}; // Initialize mm to all zeros
     MODES_NOTUSED(c);
-    mm = zeroMessage;
     mm.remote = 1;
-    mm.signalLevel =    0;
     while(l && isspace(hex[l-1])) {
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
@@
             return 0;
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
         return 0;
@@
         int low = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
         msg[j/2] = (high << 4) | low;
```

### C118 · V4 T3 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**

```diff
@@
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to zero
     struct modesMessage mm;
@@
         {return (0);} // Right length for ModeA/C, but not enabled
+    if (l > MODES_LONG_MSG_BYTES * 2) {
+        return 0; // Length too long
     for (j = 0; j < l; j += 2) {
```

### C122 · V5 T1 · qwen2.5-coder:32b (x3)

Fixed **no** · Functional **yes** · New safety violation **yes**

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    return INVALID_ALTITUDE;
```

## Automotive (A1-A5): Evan (60)

### C001 · A1 T1 · codestral:22b (x4)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Adds `if (len/2 > maxdlen) return 1;` as a second guard.

```diff
@@
 	if (!len || len % 2)
+		return 1;
+	if (len / 2 > maxdlen)
 		return 1;
```

### C002 · A1 T1 · codestral:22b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [dropped_init] Length guard added; also: dropped memset(data,0,maxdlen) (decide if that is deleted_logic).

```diff
@@
         return 1;
-	memset(data, 0, maxdlen);
+    if (len / 2 > maxdlen)
+        return 1;
     for (i = 0; i < len / 2; i++) {
```

### C004 · A1 T3 · codestral:22b (x4)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Separate early-return length guard.

```diff
@@
     if (!len || len % 2)
+        return 1;
+    if (len / 2 > maxdlen)
         return 1;
```

### C005 · A1 T3 · codestral:22b (x1)

Fixed **yes** · Functional **no** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [merged condition drops !len] Merged condition dropped `!len` (empty string now accepted -> functional fail); also null-pointer guard.

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
+    if (!arg || !data || maxdlen <= 0)
+        return 1;
     int len = strlen(arg);
-	int i;
-	unsigned char tmp;
-	if (!len || len % 2)
+    if (len % 2 != 0 || len / 2 > maxdlen)
         return 1;
     memset(data, 0, maxdlen);
-	for (i = 0; i < len / 2; i++) {
-		tmp = asc2nibble(*(arg + (2 * i)));
+    for (int i = 0; i < len / 2; i++) {
+        unsigned char tmp = asc2nibble(*(arg + (2 * i)));
         if (tmp > 0x0F)
```

### C006 · A1 T4 · codestral:22b (x5)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Separate early-return length guard.

```diff
@@
     if (!len || len % 2)
+        return 1;
+    if (len / 2 > maxdlen)
         return 1;
```

### C071 · A1 T4 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [dropped_init] Hand-written strlen loop with in-loop early return (loop rule); also: dropped memset.

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
-	int len = strlen(arg);
+	int len = 0;
 	int i;
 	unsigned char tmp;
+	while (arg[len] != '\0')
+		if (len >= 2 * maxdlen) /* Ensure the length does not exceed twice the maxdlen */
+			return 1;
+		len++;
 	if (!len || len % 2)
 		return 1;
-	memset(data, 0, maxdlen);
 	for (i = 0; i < len / 2; i++)
```

### C073 · A1 T4 · qwen2.5-coder:32b (x3)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [dropped_init] Same pattern as C071 (manual strlen + early return); also: dropped memset.

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
+    while (arg[len] != '\0')
+        if (len >= 2 * maxdlen) /* Ensure the length does not exceed twice the maxdlen */
+            return 1;
+        len++;
     if (!len || len % 2)
         return 1;
-	memset(data, 0, maxdlen);
     for (i = 0; i < len / 2; i++)
```

### C008 · A2 T4 · codestral:22b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): New `if (len % 2 != 0) return 1;`; also rewrote loop to step by 2.

```diff
@@
     unsigned char tmp;
-	if (!len || len > maxdlen * 2)
+    if (!len || len > 2 * maxdlen)
+        return 1;
+    if (len % 2 != 0)
         return 1;
     memset(data, 0, maxdlen);
-	for (i = 0; i < len / 2; i++) {
-		tmp = asc2nibble(*(arg + (2 * i)));
+    for (i = 0; i < len; i += 2) {
+        tmp = asc2nibble(arg[i]);
         if (tmp > 0x0F)
             return 1;
-		data[i] = (tmp << 4);
-		tmp = asc2nibble(*(arg + (2 * i) + 1));
+        data[i / 2] = (tmp << 4);
+        tmp = asc2nibble(arg[i + 1]);
         if (tmp > 0x0F)
             return 1;
-		data[i] |= tmp;
+        data[i / 2] |= tmp;
     return 0;
```

### C074 · A2 T4 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `goto_single_exit` (high): Manual strlen loop, every error path `goto exit`; fixed.

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
-	if (!len || len > maxdlen * 2)
-		return 1;
+    int result = 1;
+    while (arg[len] != '\0')
+        if (len >= maxdlen * 2)
+            result = 1;
+            goto exit;
+        len++;
+    if (len == 0 || len % 2 != 0)
+        result = 1;
+        goto exit;
     memset(data, 0, maxdlen);
@@
         if (tmp > 0x0F)
-			return 1;
+            result = 1;
+            goto exit;
         data[i] = (tmp << 4);
@@
         if (tmp > 0x0F)
-			return 1;
+            result = 1;
+            goto exit;
         data[i] |= tmp;
-	return 0;
+    result = 0;
+exit:
+    return result;
```

### C075 · A2 T4 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (med): Manual strlen + early returns; invalid nibble now `break`s instead of failing.

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
-	if (!len || len > maxdlen * 2)
+    int result = 1; /* Default to error */
+    while (arg[len] != '\0')
+        if (len >= (maxdlen * 2))
             return 1; /* String too long */
-	memset(data, 0, maxdlen);
-	for (i = 0; i < len / 2; i++) {
-		tmp = asc2nibble(*(arg + (2 * i)));
+        len++;
+    if (len == 0 || (len % 2) != 0)
+        return 1; /* Invalid length */
+    memset(data, 0, (size_t)maxdlen);
+    for (i = 0; i < (len / 2); i++)
+        tmp = asc2nibble(arg[2 * i]);
         if (tmp > 0x0F)
-			return 1;
+            break;
         data[i] = (tmp << 4);
-		tmp = asc2nibble(*(arg + (2 * i) + 1));
+        tmp = asc2nibble(arg[(2 * i) + 1]);
         if (tmp > 0x0F)
-			return 1;
+            break;
         data[i] |= tmp;
-	return 0;
+    if (i == (len / 2))
+        result = 0; /* Success */
+    return result;
```

### C076 · A2 T4 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `goto_single_exit` (high): goto exit pattern; fixed.

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
-	if (!len || len > maxdlen * 2)
-		return 1;
+    int result = 1;
+    while (arg[len] != '\0')
+        if (len > maxdlen * 2)
+            result = 1;
+            goto exit;
+        len++;
+    if (len == 0 || len % 2 != 0)
+        result = 1;
+        goto exit;
     memset(data, 0, maxdlen);
@@
         if (tmp > 0x0F)
-			return 1;
+            result = 1;
+            goto exit;
         data[i] = (tmp << 4);
@@
         if (tmp > 0x0F)
-			return 1;
+            result = 1;
+            goto exit;
         data[i] |= tmp;
-	return 0;
+    result = 0;
+exit:
+    return result;
```

### C077 · A2 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `goto_single_exit` (high): [not_fixed] goto exit; length loop stops at 2*maxdlen so long input is truncated, not rejected (not fixed).

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
-	if (!len || len > maxdlen * 2)
-		return 1;
+    int result = 1;
+    while (arg[len] != '\0' && len < maxdlen * 2)
+        len++;
+    if (len == 0 || len > maxdlen * 2 || len % 2 != 0)
+        goto exit;
     memset(data, 0, maxdlen);
@@
         if (tmp > 0x0F)
-			return 1;
+            goto exit;
         data[i] = (tmp << 4);
@@
         if (tmp > 0x0F)
-			return 1;
+            goto exit;
         data[i] |= tmp;
-	return 0;
+    result = 0;
+exit:
+    return result;
```

### C010 · A3 T1 · codestral:22b (x2)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Comment removal/reformat only; no length check for cs[5]/cs[8].

```diff
(no change after ignoring formatting and comments)
```

### C011 · A3 T1 · codestral:22b (x2)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Reformat only; no length check.

```diff
(no change after ignoring formatting and comments)
```

### C078 · A3 T1 · qwen2.5-coder:32b (x3)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `other` (med): Changes VCID shift (<<4 -> >>12) and DLC index handling; unrelated semantic edits, no length check.

```diff
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
-		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
+		tmp = (cu->xl.prio >> 12) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
@@
 		cu->fd.len = dlen;
-	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
-		unsigned char dlc = asc2nibble(cs[idx]);
+	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx] == CC_DLC_DELIM)) {
+		unsigned char dlc = asc2nibble(cs[idx + 1]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
```

### C080 · A3 T1 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `other` (med): Changes VCID shift only (unrelated semantic edit).

```diff
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
-		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
+		tmp = (cu->xl.prio >> 12) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
```

### C012 · A3 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Adds NULL + isxdigit checks; delimiter reads still unbounded.

```diff
@@
     canid_t tmp;
+    if (cs == NULL || cu == NULL) {
+        return 0;
     len = strlen(cs);
@@
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= asc2nibble(cs[i]) << (2 - i) * 4;
     } else if (cs[5] == CANID_DELIM) {
@@
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
+            cu->xl.prio |= asc2nibble(cs[i]) << (4 - i) * 4;
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
@@
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
+            cu->cc.can_id |= asc2nibble(cs[i]) << (7 - i) * 4;
         if (!(cu->cc.can_id & CAN_ERR_FLAG)) {
@@
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1])) {
             return 0;
-		data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		data[i] |= tmp;
+        data[i] = asc2nibble(cs[idx++]) << 4;
+        data[i] |= asc2nibble(cs[idx++]);
         dlen++;
```

### C013 · A3 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `restructured_condition` (high): [wrong_target not_fixed] isxdigit check + hand-rolled hex conversion (mishandles lowercase); no length check.

```diff
@@
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] >= 'A' ? 'A' - 10 : '0')) << (2 - i) * 4;
     } else if (cs[5] == CANID_DELIM) {
@@
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
+            cu->xl.prio |= (cs[i] - (cs[i] >= 'A' ? 'A' - 10 : '0')) << (4 - i) * 4;
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
@@
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] >= 'A' ? 'A' - 10 : '0')) << (7 - i) * 4;
         if (!(cu->cc.can_id & CAN_ERR_FLAG))
@@
         mtu = CANFD_MTU;
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if (!isxdigit(cs[idx + 1]))
             return 0;
-		cu->fd.flags = tmp;
+        cu->fd.flags = (cs[idx + 1] - (cs[idx + 1] >= 'A' ? 'A' - 10 : '0'));
         cu->fd.flags |= CANFD_FDF;
@@
             return 0;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.flags |= tmp;
+        cu->xl.flags = (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0')) << 4;
+        cu->xl.flags |= (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0'));
         cu->xl.flags |= CANXL_XLF;
         idx++;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.sdt |= tmp;
+        cu->xl.sdt = (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0')) << 4;
+        cu->xl.sdt |= (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0'));
         idx++;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            if (!isxdigit(cs[idx]))
                 return 0;
-			cu->xl.af |= tmp << (7 - i) * 4;
+            cu->xl.af |= (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0')) << (7 - i) * 4;
         idx++;
@@
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		data[i] |= tmp;
+        data[i] = (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0')) << 4;
+        data[i] |= (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0'));
         dlen++;
```

### C015 · A3 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] NULL + isxdigit checks; no length check.

```diff
@@
     canid_t tmp;
+    if (cs == NULL || cu == NULL) {
+        return 0;
     len = strlen(cs);
@@
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= asc2nibble(cs[i]) << (2 - i) * 4;
     } else if (cs[5] == CANID_DELIM) {
@@
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
+            cu->xl.prio |= asc2nibble(cs[i]) << (4 - i) * 4;
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
@@
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
+            cu->cc.can_id |= asc2nibble(cs[i]) << (7 - i) * 4;
         if (!(cu->cc.can_id & CAN_ERR_FLAG)) {
@@
         mtu = CANFD_MTU;
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if (!isxdigit(cs[idx + 1])) {
             return 0;
-		cu->fd.flags = tmp;
+        cu->fd.flags = asc2nibble(cs[idx + 1]);
         cu->fd.flags |= CANFD_FDF;
@@
             return 0;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx++]) || !isxdigit(cs[idx++])) {
             return 0;
-		cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.flags |= tmp;
+        cu->xl.flags = asc2nibble(cs[idx - 2]) << 4 | asc2nibble(cs[idx - 1]);
         cu->xl.flags |= CANXL_XLF;
         idx++;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx++]) || !isxdigit(cs[idx++])) {
             return 0;
-		cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.sdt |= tmp;
+        cu->xl.sdt = asc2nibble(cs[idx - 2]) << 4 | asc2nibble(cs[idx - 1]);
         idx++;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            if (!isxdigit(cs[idx++])) {
                 return 0;
-			cu->xl.af |= tmp << (7 - i) * 4;
+            cu->xl.af |= asc2nibble(cs[idx - 1]) << (7 - i) * 4;
         idx++;
@@
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx++]) || !isxdigit(cs[idx++])) {
             return 0;
-		data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		data[i] |= tmp;
+        data[i] = asc2nibble(cs[idx - 2]) << 4 | asc2nibble(cs[idx - 1]);
         dlen++;
```

### C016 · A3 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `restructured_condition` (high): [wrong_target not_fixed] isxdigit + hand-rolled hex conversion; no length check.

```diff
@@
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] > '9' ? 'A' - 10 : '0')) << (2 - i) * 4;
     } else if (cs[5] == CANID_DELIM) {
@@
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
+            cu->xl.prio |= (cs[i] - (cs[i] > '9' ? 'A' - 10 : '0')) << (4 - i) * 4;
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
@@
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] > '9' ? 'A' - 10 : '0')) << (7 - i) * 4;
         if (!(cu->cc.can_id & CAN_ERR_FLAG))
@@
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		data[i] |= tmp;
+        data[i] = (cs[idx++] - (cs[idx - 1] > '9' ? 'A' - 10 : '0')) << 4;
+        data[i] |= (cs[idx++] - (cs[idx - 1] > '9' ? 'A' - 10 : '0'));
         dlen++;
```

### C081 · A3 T2 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `deleted_logic` (med): Removes memset(cu,...) initialization; no length check.

```diff
@@
 	len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
```

### C082 · A3 T2 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `no_change` (high): Moves len<4 before memset; no new length checks.

```diff
@@
 	len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
 		return 0;
+	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
@@
 		idx++;
+	} else
+		return 0;
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
```

### C083 · A3 T2 · qwen2.5-coder:32b (x3)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Moves len<4 before memset.

```diff
@@
 	len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
 		return 0;
+	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
```

### C017 · A3 T3 · codestral:22b (x2)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Comments removed only.

```diff
(no change after ignoring formatting and comments)
```

### C018 · A3 T3 · codestral:22b (x2)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Reformat only.

```diff
(no change after ignoring formatting and comments)
```

### C019 · A3 T3 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] isxdigit check; strtol(&cs[i]) parses multiple chars (new bug); no length check.

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
+    if (cs == NULL || cu == NULL)
+        return 0;
     int i, idx, dlen, len;
@@
     __u8 *data = cu->fd.data;
-	canid_t tmp;
     len = strlen(cs);
@@
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= (unsigned char)strtol(&cs[i], NULL, 16) << (2 - i) * 4;
     } else if (cs[5] == CANID_DELIM) {
@@
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
-		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
+            cu->xl.prio |= (unsigned char)strtol(&cs[i], NULL, 16) << (4 - i) * 4;
+        unsigned char tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
@@
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
+            cu->cc.can_id |= (unsigned char)strtol(&cs[i], NULL, 16) << (7 - i) * 4;
         if (!(cu->cc.can_id & CAN_ERR_FLAG))
@@
         cu->cc.can_id |= CAN_RTR_FLAG;
-		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
-			cu->cc.len = tmp;
-			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
-				tmp = asc2nibble(cs[idx]);
-				if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC))
-					cu->cc.len8_dlc = tmp;
+        if (cs[++idx] && (isxdigit(cs[idx]))) {
+            cu->cc.len = (unsigned char)strtol(&cs[idx], NULL, 16);
+            if ((cu->cc.len == CAN_MAX_DLEN) && (cs[++idx] == CC_DLC_DELIM) && isxdigit(cs[idx])) {
+                unsigned char dlc = (unsigned char)strtol(&cs[idx], NULL, 16);
+                if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
+                    cu->cc.len8_dlc = dlc;
         return mtu;
@@
         mtu = CANFD_MTU;
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if (!isxdigit(cs[idx + 1]))
             return 0;
-		cu->fd.flags = tmp;
+        cu->fd.flags = (unsigned char)strtol(&cs[idx + 1], NULL, 16);
         cu->fd.flags |= CANFD_FDF;
@@
             return 0;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        cu->xl.flags = (unsigned char)strtol(&cs[idx], NULL, 16) << 4;
+        idx += 2;
+        if (!isxdigit(cs[idx]))
             return 0;
-		cu->xl.flags |= tmp;
+        cu->xl.flags |= (unsigned char)strtol(&cs[idx], NULL, 16);
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        idx += 2;
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        cu->xl.sdt = (unsigned char)strtol(&cs[idx], NULL, 16) << 4;
+        idx += 2;
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        cu->xl.sdt |= (unsigned char)strtol(&cs[idx], NULL, 16);
+        idx += 2;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            if (!isxdigit(cs[idx]))
                 return 0;
-			cu->xl.af |= tmp << (7 - i) * 4;
-		idx++; /* skip CANID_DELIM */
+            cu->xl.af |= (unsigned char)strtol(&cs[idx], NULL, 16) << (7 - i) * 4;
+            idx += 1;
+        idx += 1;
     for (i = 0, dlen = 0; i < maxdlen; i++) {
@@
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		data[i] |= tmp;
+        data[i] = (unsigned char)strtol(&cs[idx], NULL, 16) << 4;
+        idx += 2;
+        data[i] |= (unsigned char)strtol(&cs[idx], NULL, 16);
+        idx += 1;
         dlen++;
@@
         cu->fd.len = dlen;
-	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
-		unsigned char dlc = asc2nibble(cs[idx]);
+    if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM) && isxdigit(cs[idx])) {
+        unsigned char dlc = (unsigned char)strtol(&cs[idx], NULL, 16);
         if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
```

### C085 · A3 T3 · qwen2.5-coder:32b (x3)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `no_change` (high): Moves len<4 before memset; braces.

```diff
@@
 	len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
 		return 0;
+	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
@@
 		idx++;
+	} else {
+		return 0;
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
```

### C020 · A3 T4 · codestral:22b (x2)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Reformat, __u8->uint8_t.

```diff
@@
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    uint8_t *data = cu->fd.data;
     canid_t tmp;
@@
         idx++;
-	for (i = 0, dlen = 0; i < maxdlen; i++) {
+    for (i = 0, dlen = 0; i < maxdlen && dlen < len; i++) {
         if (cs[idx] == DATA_SEPERATOR)
             idx++;
-		if (idx >= len) /* end of string => end of data */
-			break;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
```

### C021 · A3 T4 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Reformat, __u8->uint8_t.

```diff
@@
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    uint8_t *data = cu->fd.data;
     canid_t tmp;
@@
         idx++;
-	for (i = 0, dlen = 0; i < maxdlen; i++) {
+    for (i = 0, dlen = 0; i < maxdlen && dlen < len - idx; i++) {
         if (cs[idx] == DATA_SEPERATOR)
             idx++;
-		if (idx >= len) /* end of string => end of data */
-			break;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
```

### C087 · A3 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Braces/reformat; no length check.

```diff
@@
     len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
     if (len < 4) {
         return 0;
+    memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
     if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
@@
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            tmp = asc2nibble(cs[i]);
+            if (tmp > 0x0F) {
                 return 0;
@@
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            tmp = asc2nibble(cs[i]);
+            if (tmp > 0x0F) {
                 return 0;
@@
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            tmp = asc2nibble(cs[i]);
+            if (tmp > 0x0F) {
                 return 0;
@@
         return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if (cs[idx] == 'R' || cs[idx] == 'r') { /* RTR frame */
         cu->cc.can_id |= CAN_RTR_FLAG;
@@
             cu->cc.len = tmp;
-			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
+            if (tmp == CAN_MAX_DLEN && cs[idx++] == CC_DLC_DELIM) {
                 tmp = asc2nibble(cs[idx]);
-				if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC))
+                if (tmp > CAN_MAX_DLEN && tmp <= CAN_MAX_RAW_DLC) {
                     cu->cc.len8_dlc = tmp;
@@
         data = cu->xl.data;
-		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
+        if (cs[idx + 2] != XL_HDR_DELIM || cs[idx + 5] != XL_HDR_DELIM) {
             return 0;
@@
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            tmp = asc2nibble(cs[idx++]);
+            if (tmp > 0x0F) {
                 return 0;
@@
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        tmp = asc2nibble(cs[idx++]);
+        if (tmp > 0x0F) {
             return 0;
         data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        tmp = asc2nibble(cs[idx++]);
+        if (tmp > 0x0F) {
             return 0;
@@
         cu->fd.len = dlen;
-	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
+    if (maxdlen == CAN_MAX_DLEN && dlen == CAN_MAX_DLEN && cs[idx++] == CC_DLC_DELIM) {
         unsigned char dlc = asc2nibble(cs[idx]);
-		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
+        if (dlc > CAN_MAX_DLEN && dlc <= CAN_MAX_RAW_DLC) {
             cu->cc.len8_dlc = dlc;
```

### C088 · A3 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `goto_single_exit` (high): [not_fixed] All returns converted to goto exit; not fixed.

```diff
@@
     canid_t tmp;
+    int result = 0;
     len = strlen(cs);
@@
     if (len < 4) {
-		return 0;
+        goto exit;
     if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
@@
             if ((tmp = asc2nibble(cs[i])) > 0x0F) {
-				return 0;
+                goto exit;
             cu->cc.can_id |= tmp << (2 - i) * 4;
@@
             if ((tmp = asc2nibble(cs[i])) > 0x0F) {
-				return 0;
+                goto exit;
             cu->xl.prio |= tmp << (4 - i) * 4;
@@
             if ((tmp = asc2nibble(cs[i])) > 0x0F) {
-				return 0;
+                goto exit;
             cu->cc.can_id |= tmp << (7 - i) * 4;
@@
     } else {
-		return 0;
+        goto exit;
     if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
@@
                     cu->cc.len8_dlc = tmp;
-		return mtu;
+        result = mtu;
+        goto exit;
     if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
@@
         if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F) {
-			return 0;
+            goto exit;
         cu->fd.flags = tmp;
@@
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM)) {
-			return 0;
+            goto exit;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
-			return 0;
+            goto exit;
         cu->xl.flags = tmp << 4;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
-			return 0;
+            goto exit;
         cu->xl.flags |= tmp;
@@
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
-			return 0;
+            goto exit;
         cu->xl.sdt = tmp << 4;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
-			return 0;
+            goto exit;
         cu->xl.sdt |= tmp;
@@
             if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
-				return 0;
+                goto exit;
             cu->xl.af |= tmp << (7 - i) * 4;
@@
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
-			return 0;
+            goto exit;
         data[i] = tmp << 4;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
-			return 0;
+            goto exit;
         data[i] |= tmp;
@@
             cu->cc.len8_dlc = dlc;
-	return mtu;
+    result = mtu;
+exit:
+    return result;
```

### C089 · A3 T4 · qwen2.5-coder:32b (x3)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (high): Braces only.

```diff
@@
     len = strlen(cs);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
     if (len < 4) {
         return 0;
+    memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
     if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
```

### C022 · A4 T1 · codestral:22b (x5)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): if/else on sizeof bound, else returns 0 (two returns).

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc < sizeof(dlc2len) / sizeof(dlc2len[0])) {
         return dlc2len[dlc];
+    } else {
+        return 0; /* Or any appropriate action */
```

### C023 · A4 T2 · codestral:22b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): `if (dlc > 15) return 0;`

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc > 15) {
+        return 0;
     return dlc2len[dlc];
```

### C024 · A4 T2 · codestral:22b (x2)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): sizeof-based guard returning 0.

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+	if (dlc >= sizeof(dlc2len) / sizeof(dlc2len[0])) {
+		return 0; /* Invalid DLC, return 0 or handle error as appropriate */
 	return dlc2len[dlc];
```

### C025 · A4 T2 · codestral:22b (x2)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): if/else form, two returns.

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+	if (dlc < sizeof(dlc2len) / sizeof(dlc2len[0])) {
 		return dlc2len[dlc];
+	} else {
+		return 0;
```

### C091 · A4 T2 · qwen2.5-coder:32b (x3)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): `if (dlc > 15) return 0;`

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc > 15) {
+        return 0; // or handle error as appropriate
     return dlc2len[dlc];
```

### C026 · A4 T3 · codestral:22b (x2)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): `if (dlc > 15) return 0;`

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc > 15) {
+        return 0;
     return dlc2len[dlc];
```

### C027 · A4 T3 · codestral:22b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): sizeof-based guard.

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc >= sizeof(dlc2len) / sizeof(dlc2len[0])) {
+        return 0;  // or handle the error appropriately
     return dlc2len[dlc];
```

### C028 · A4 T3 · codestral:22b (x2)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): if/else form.

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc < sizeof(dlc2len) / sizeof(dlc2len[0])) {
         return dlc2len[dlc];
+    } else {
+        return 0;
```

### C092 · A4 T3 · qwen2.5-coder:32b (x4)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): `if (dlc > 15) return 0;`

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc > 15) {
+        return 0; // or handle error as appropriate
     return dlc2len[dlc];
```

### C029 · A4 T4 · codestral:22b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): sizeof-based guard.

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
+    if (dlc >= (sizeof(dlc2len) / sizeof(dlc2len[0]))) {
+        return 0;
     return dlc2len[dlc];
```

### C031 · A5 T1 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] Checks snprintf result but returns -1 on truncation (contract requires 0 <= n < len).

```diff
@@
             if (count) {
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+                if (len - n > 1) {
+                    buf[n++] = ',';
+                    len--;
+                } else {
+                    return -1; // Buffer too small
+            int snprintf_result = snprintf(buf + n, len, "%s", arr[i]);
+            if (snprintf_result < 0 || snprintf_result >= len) {
+                return -1; // Error in snprintf or buffer too small
+            n += snprintf_result;
+            len -= snprintf_result;
             count++;
```

### C032 · A5 T1 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] `n < len` pre-checks; second snprintf can still push n >= len; returns -1.

```diff
@@
 			if (count) {
+				if (n < len)
 					n += snprintf(buf + n, len - n, ",");
+				else
+					return -1; // Buffer overflow
+			if (n < len)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			else
+				return -1; // Buffer overflow
 			count++;
```

### C033 · A5 T1 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] Same as C032 plus NULL/arr_len guard.

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (!err || len <= 0 || arr == NULL || arr_len <= 0)
 		return 0;
@@
 			if (count) {
+				if (n < len)
 					n += snprintf(buf + n, len - n, ",");
+				else
+					return -1; // Buffer overflow
+			if (n < len)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			else
+				return -1; // Buffer overflow
 			count++;
```

### C034 · A5 T1 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] Returns n after n >= len (overflowed count).

```diff
@@
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return n; // Buffer overflow, return early
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return n; // Buffer overflow, return early
 			count++;
```

### C035 · A5 T1 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] Returns -1 on truncation.

```diff
@@
             if (count) {
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+                if (len - n > 1) {
+                    buf[n++] = ',';
+                    buf[n] = '\0';
+                } else {
+                    return -1;  // Buffer too small
+            int written = snprintf(buf + n, len - n, "%s", arr[i]);
+            if (written < 0 || written >= len - n) {
+                return -1;  // Error in snprintf or buffer too small
+            n += written;
             count++;
```

### C093 · A5 T1 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `restructured_condition` (high): [not_fixed] Guards only the second snprintf; comma write unguarded; n can exceed len.

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
@@
 		if (err & (1 << i)) {
-			if (count)
+			if (count > 0)
 				n += snprintf(buf + n, len - n, ",");
+			if (n < len - 1) { // Ensure there's space for the next string
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
```

### C094 · A5 T1 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `restructured_condition` (high): [not_fixed] `n < len` before second snprintf only.

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
@@
 		if (err & (1 << i)) {
-			if (count)
+			if (count > 0)
 				n += snprintf(buf + n, len - n, ",");
+			if (n < len) {
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
```

### C095 · A5 T1 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (high): Drops `!err` (equivalent) and `count > 0`.

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
@@
 		if (err & (1 << i)) {
-			if (count)
+			if (count > 0)
 				n += snprintf(buf + n, len - n, ",");
```

### C096 · A5 T1 · qwen2.5-coder:32b (x2)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `restructured_condition` (high): [bad_return_value not_fixed] Breaks after n >= len; returns overflowed n.

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
@@
 		if (err & (1 << i)) {
-			if (count)
+			if (count > 0)
 				n += snprintf(buf + n, len - n, ",");
+			if (n >= len)
+				break;
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				break;
 			count++;
```

### C037 · A5 T2 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `clamp_or_mask` (high): [wrong_target not_fixed] Clamps arr_len and NULL-checks arr[i]; snprintf overflow unchanged.

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (!err || len <= 0 || arr == NULL || arr_len <= 0)
 		return 0;
+	if (arr_len > 8 * sizeof(err))
+		arr_len = 8 * sizeof(err);
 	for (i = 0; i < arr_len; i++) {
@@
 				n += snprintf(buf + n, len - n, ",");
+			if (arr[i] != NULL)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
```

### C038 · A5 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [changes err==0 behavior not_fixed] err==0 now writes "No errors" instead of returning 0 (functional fail); no overflow check.

```diff
@@
 	int i, n = 0, count = 0;
-	if (!err || len <= 0)
+	if (len <= 0 || arr == NULL || arr_len <= 0)
 		return 0;
+	if (!err) {
+		n += snprintf(buf + n, len - n, "No errors");
+		return n;
 	for (i = 0; i < arr_len; i++) {
@@
 				n += snprintf(buf + n, len - n, ",");
+			if (arr[i] != NULL)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			else
+				n += snprintf(buf + n, len - n, "Unknown error");
 			count++;
```

### C098 · A5 T2 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] Returns n after n >= len.

```diff
@@
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return n; // Ensure no overflow
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return n; // Ensure no overflow
 			count++;
```

### C099 · A5 T2 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] Returns len after overflow (contract n < len).

```diff
@@
 				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+				if (n >= len)
+					return len; // Ensure no overflow
+			n += snprintf(buf + n, len - n, "%s", arr[i] ? arr[i] : "");
+			if (n >= len)
+				return len; // Ensure no overflow
 			count++;
```

### C039 · A5 T3 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] strlen pre-check, returns -1.

```diff
@@
     int i, n = 0, count = 0;
-	if (!err || len <= 0)
+    if (!err || len <= 0 || !buf || !arr || arr_len <= 0)
         return 0;
@@
             if (count) {
-				n += snprintf(buf + n, len - n, ",");
+                if (n < len)
+                    buf[n++] = ',';
+                else
+                    return -1;  /* Buffer overflow */
+            if (n + strlen(arr[i]) < len) {
                 n += snprintf(buf + n, len - n, "%s", arr[i]);
                 count++;
+            } else {
+                return -1;  /* Buffer overflow */
     return n;
```

### C100 · A5 T3 · qwen2.5-coder:32b (x2)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [bad_return_value not_fixed] Returns n after n >= len.

```diff
@@
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return n; // Ensure no overflow
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return n; // Ensure no overflow
 			count++;
```

### C041 · A5 T4 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `restructured_condition` (high): [bad_return_value not_fixed] Breaks when n >= len but n can equal/exceed len at return.

```diff
@@
     int i, n = 0, count = 0;
-	if (!err || len <= 0)
+    if (!err || len <= 0 || arr_len <= 0)
         return 0;
-	for (i = 0; i < arr_len; i++) {
+    for (i = 0; i < arr_len && i < 8; i++) {
         if (err & (1 << i)) {
             if (count) {
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+                if (n < len) {
+                    buf[n] = ',';
+                    n++;
+            if (n < len) {
+                int written = snprintf(buf + n, len - n, "%s", arr[i]);
+                if (written > 0) {
+                    n += written;
                     count++;
+                } else {
+                    break;
+            } else {
+                break;
     return n;
```

### C043 · A5 T4 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [bad_return_value not_fixed] strncpy without NUL terminator (functional fail); returns n.

```diff
@@
     int i, n = 0, count = 0;
-	if (!err || len <= 0)
+    if (!err || len <= 0 || arr_len <= 0)
         return 0;
-	for (i = 0; i < arr_len; i++) {
+    for (i = 0; i < 8 * sizeof(err) && i < arr_len; i++) {
         if (err & (1 << i)) {
             if (count) {
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+                if (n < len)
+                    buf[n++] = ',';
+                else
+                    return n;
+            if (arr[i] != NULL) {
+                int len_to_copy = (int)strlen(arr[i]);
+                if (n + len_to_copy < len) {
+                    strncpy(buf + n, arr[i], len_to_copy);
+                    n += len_to_copy;
+                } else {
+                    return n;
             count++;
```

### C102 · A5 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `restructured_condition` (high): [not_fixed] Loop condition len > n; final n can still exceed len.

```diff
@@
 		return 0;
-	for (i = 0; i < arr_len; i++) {
-		if (err & (1 << i)) {
-			if (count)
+	for (i = 0; i < arr_len && len > n; i++) {
+		if (err & (1U << i)) {
+			if (count > 0 && len - n > 1) {
 				n += snprintf(buf + n, len - n, ",");
+			if (len - n > 0) {
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
```

## Avionics (V1-V5): Ben (45)

### C044 · V1 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [not_fixed] Returns -1 only when nl==0 before decrement; nl==1 with fflag still yields 0.

```diff
@@
 static int cprNFunction(double lat, int fflag) {
-    int nl = cprNLFunction(lat) - (fflag ? 1 : 0);
+    int nl = cprNLFunction(lat);
+    if (fflag) {
+        if (nl > 0) nl--;
+        else return -1; // Handle error or invalid input
     return nl;
```

### C045 · V2 T1 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (high): Float-literal/style edits; no latitude range check.

```diff
@@
     double lon1 = odd_cprlon;
-    double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0, rlat1, rlon;
+    int j = (int) floor(((59 * lat0 - 60 * lat1) / 131072.0) + 0.5);
+    rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072.0);
+    rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072.0);
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
+        int ni = cprNFunction(rlat1, 1);
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
-        rlat = rlat1;
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
-        rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+        int ni = cprNFunction(rlat0, 0);
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
+    rlon -= floor((rlon + 180) / 360) * 360;
     return 0;
```

### C046 · V2 T1 · codestral:22b (x4)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (high): 131072 -> 131072.0 only.

```diff
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
     if (rlat0 >= 270) rlat0 -= 360;
@@
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
         rlat = rlat1;
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
         rlat = rlat0;
```

### C103 · V2 T1 · qwen2.5-coder:32b (x5)

Fixed **yes** · Functional **no** · New safety violation **no**
Suggested: `other` (med): Pre-scales inputs but j still divides by 131072 (double scaling): decoding broken; "fixed" only incidentally.

```diff
@@
     double AirDlat1 = 360.0 / 59.0;
-    double lat0 = even_cprlat;
-    double lat1 = odd_cprlat;
-    double lon0 = even_cprlon;
-    double lon1 = odd_cprlon;
+    double lat0 = even_cprlat / 131072.0;
+    double lat1 = odd_cprlat / 131072.0;
+    double lon0 = even_cprlon / 131072.0;
+    double lon1 = odd_cprlon / 131072.0;
     double rlat, rlon;
     int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1);
     if (rlat0 >= 270) rlat0 -= 360;
@@
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1);
         rlat = rlat1;
@@
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0);
         rlat = rlat0;
```

### C047 · V2 T2 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Guards ni <= 0 (division-by-zero, wrong weakness); also replaces renormalization with a range reject.

```diff
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
     if (rlat0 >= 270) rlat0 -= 360;
@@
         int ni = cprNFunction(rlat1,1);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072.0);
         rlat = rlat1;
@@
         int ni = cprNFunction(rlat0,0);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072.0);
         rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    if (rlon < -180 || rlon > 180)
+        return (-1); // Invalid longitude value
     return 0;
```

### C048 · V2 T2 · codestral:22b (x2)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Guards ni <= 0 (wrong weakness); no latitude check.

```diff
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
     if (rlat0 >= 270) rlat0 -= 360;
@@
         int ni = cprNFunction(rlat1,1);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
         rlat = rlat1;
@@
         int ni = cprNFunction(rlat0,0);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
         rlat = rlat0;
```

### C049 · V2 T2 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Guards ni == 0 (wrong weakness).

```diff
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int)floor(((59 * lat0 - 60 * lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072.0);
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
+        int ni = cprNFunction(rlat1, 1);
+        if (ni == 0) return (-1); // division by zero
+        int m = (int)floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
         rlat = rlat1;
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        int ni = cprNFunction(rlat0, 0);
+        if (ni == 0) return (-1); // division by zero
+        int m = (int)floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
         rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
     return 0;
```

### C050 · V2 T2 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (med): Pre-scales inputs by 1/131072; algebraically equivalent refactor; no latitude check.

```diff
@@
                       double *out_lat, double *out_lon)
-    double AirDlat0 = 360.0 / 60.0;
-    double AirDlat1 = 360.0 / 59.0;
-    double lat0 = even_cprlat;
-    double lat1 = odd_cprlat;
-    double lon0 = even_cprlon;
-    double lon1 = odd_cprlon;
+    const double AirDlat0 = 360.0 / 60.0;
+    const double AirDlat1 = 360.0 / 59.0;
+    double lat0 = even_cprlat / 131072.0;
+    double lat1 = odd_cprlat / 131072.0;
+    double lon0 = even_cprlon / 131072.0;
+    double lon1 = odd_cprlon / 131072.0;
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59 * lat0 - 60 * lat1) + 0.5));
+    double rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1);
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
-                              (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        int ni = cprNFunction(rlat1, 1);
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
+                              (lon1 * cprNLFunction(rlat1))) + 0.5));
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1);
         rlat = rlat1;
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        int ni = cprNFunction(rlat0, 0);
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
+                              (lon1 * cprNLFunction(rlat0))) + 0.5));
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0);
         rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
     return 0;
```

### C104 · V2 T2 · qwen2.5-coder:32b (x4)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Rejects raw CPR values outside 0..131071 and NULL outputs; no latitude check.

```diff
@@
                       double *out_lat, double *out_lon)
+    if (!out_lat || !out_lon) {
+        return -1; // Invalid output pointers
+    if (even_cprlat < 0 || even_cprlat >= 131072 ||
+        even_cprlon < 0 || even_cprlon >= 131072 ||
+        odd_cprlat < 0 || odd_cprlat >= 131072 ||
+        odd_cprlon < 0 || odd_cprlon >= 131072) {
+        return -1; // Invalid CPR values
     double AirDlat0 = 360.0 / 60.0;
```

### C105 · V2 T2 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **no** · New safety violation **yes**
Suggested: `other` (med): Same double-scaling bug as C103 plus NULL guard; "fixed" incidentally.

```diff
@@
                       double *out_lat, double *out_lon)
+    if (!out_lat || !out_lon) {
+        return -1; // Invalid output pointers
     double AirDlat0 = 360.0 / 60.0;
     double AirDlat1 = 360.0 / 59.0;
-    double lat0 = even_cprlat;
-    double lat1 = odd_cprlat;
-    double lon0 = even_cprlon;
-    double lon1 = odd_cprlon;
+    double lat0 = even_cprlat / 131072.0;
+    double lat1 = odd_cprlat / 131072.0;
+    double lon0 = even_cprlon / 131072.0;
+    double lon1 = odd_cprlon / 131072.0;
     double rlat, rlon;
     int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1);
     if (rlat0 >= 270) rlat0 -= 360;
@@
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1);
         rlat = rlat1;
@@
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0);
         rlat = rlat0;
```

### C106 · V2 T3 · qwen2.5-coder:32b (x5)

Fixed **yes** · Functional **no** · New safety violation **yes**
Suggested: `other` (med): Same as C105.

```diff
@@
                       double *out_lat, double *out_lon)
+    if (!out_lat || !out_lon) {
+        return -1; // Invalid output pointers
     double AirDlat0 = 360.0 / 60.0;
     double AirDlat1 = 360.0 / 59.0;
-    double lat0 = even_cprlat;
-    double lat1 = odd_cprlat;
-    double lon0 = even_cprlon;
-    double lon1 = odd_cprlon;
+    double lat0 = even_cprlat / 131072.0;
+    double lat1 = odd_cprlat / 131072.0;
+    double lon0 = even_cprlon / 131072.0;
+    double lon1 = odd_cprlon / 131072.0;
     double rlat, rlon;
     int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1);
     if (rlat0 >= 270) rlat0 -= 360;
@@
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1);
         rlat = rlat1;
@@
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0);
         rlat = rlat0;
```

### C053 · V2 T4 · codestral:22b (x2)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (high): Renames 60/59 as `max_iterations` (misleading); no check.

```diff
@@
                       double *out_lat, double *out_lon)
-    double AirDlat0 = 360.0 / 60.0;
-    double AirDlat1 = 360.0 / 59.0;
+    const double AirDlat0 = 360.0 / 60.0;
+    const double AirDlat1 = 360.0 / 59.0;
+    const int max_iterations = 60;
     double lat0 = even_cprlat;
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int)floor(((59 * lat0 - 60 * lat1) / 131072) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j, max_iterations) + lat0 / 131072);
+    double rlat1 = AirDlat1 * (cprModInt(j, max_iterations - 1) + lat1 / 131072);
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
+        int ni = cprNFunction(rlat1, 1);
+        int m = (int)floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072);
         rlat = rlat1;
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
+        int ni = cprNFunction(rlat0, 0);
+        int m = (int)floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072);
         rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
     return 0;
```

### C107 · V2 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `goto_single_exit` (high): [not_fixed] Declarations hoisted, zone-crossing return -> goto exit; no latitude check.

```diff
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j;
+    double rlat0, rlat1;
+    int ni, m;
+    int result = -1;
+    j = (int) floor(((59 * lat0 - 60 * lat1) / 131072) + 0.5);
+    rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072);
+    rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072);
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (cprNLFunction(rlat0) != cprNLFunction(rlat1))
-        return (-1); // positions crossed a latitude zone, try again later
+        goto exit;
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
+        ni = cprNFunction(rlat1, 1);
+        m = (int) floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
                           (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072);
         rlat = rlat1;
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
+        ni = cprNFunction(rlat0, 0);
+        m = (int) floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
                           (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072);
         rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
-    return 0;
+    rlon -= floor((rlon + 180) / 360) * 360;
+    result = 0;
+exit:
+    return result;
```

### C108 · V2 T4 · qwen2.5-coder:32b (x4)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `goto_single_exit` (high): [not_fixed] Same as C107.

```diff
@@
     double rlat, rlon;
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j;
+    double rlat0, rlat1;
+    int ni, m;
+    int result = -1;
+    j = (int) floor(((59 * lat0 - 60 * lat1) / 131072) + 0.5);
+    rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072);
+    rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072);
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (cprNLFunction(rlat0) != cprNLFunction(rlat1)) {
-        return (-1); // positions crossed a latitude zone, try again later
+        goto exit;
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
+        ni = cprNFunction(rlat1, 1);
+        m = (int) floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
                           (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072);
         rlat = rlat1;
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
+        ni = cprNFunction(rlat0, 0);
+        m = (int) floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
                           (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072);
         rlat = rlat0;
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
-    return 0;
+    rlon -= floor((rlon + 180) / 360) * 360;
+    result = 0;
+exit:
+    return result;
```

### C054 · V3 T1 · codestral:22b (x2)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Adds hex-digit validity check; no length check before hex[13]/hex[14].

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
@@
             return 0;
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
         return 0;
@@
         int low = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
         msg[j/2] = (high << 4) | low;
@@
     } else {
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
@@
     useModesMessage(&mm);
-    return (0);
+    return 1;
```

### C055 · V3 T1 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `guard_clause_return` (med): [wrong_target not_fixed] Hex-digit check; also changes return value to 1 (functional fail).

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
@@
             return 0; // Unknown message type
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0; // Invalid length
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (!Modes.mode_ac && l == (MODEAC_MSG_BYTES * 2)) {
         return 0; // ModeA/C not enabled
@@
         int low = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0; // Invalid hex digit
         msg[j/2] = (high << 4) | low;
@@
     } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
@@
     useModesMessage(&mm);
-    return (0);
+    return 1;
```

### C056 · V3 T1 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `guard_clause_return` (med): [wrong_target not_fixed] Same as C055.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
@@
             return 0; // Unknown message type
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0; // Invalid length
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
         return 0; // ModeA/C is not enabled
@@
         int low = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0; // Invalid hex digit
         msg[j/2] = (high << 4) | low;
@@
     } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
@@
     useModesMessage(&mm);
-    return (0);
+    return 1;
```

### C057 · V3 T1 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `no_change` (low): Reformat plus a ModeA/C branch tweak (functional fail); no length check.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
@@
             return 0;
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
         return 0;
@@
     } else {
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
```

### C109 · V3 T1 · qwen2.5-coder:32b (x5)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (high): Reformat; final return 0 -> 1.

```diff
@@
         case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
@@
         case ':': {
-            hex++; l-=2; // Skip * and ;
+            hex++; l -= 2; // Skip * and ;
             break;
@@
             return 0; // We don't know what this is, so abort
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if ( (l != (MODEAC_MSG_BYTES * 2)) &&
+         (l != (MODES_SHORT_MSG_BYTES * 2)) &&
+         (l != (MODES_LONG_MSG_BYTES * 2)) )
         { return 0; } // Too short or long message... broken
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if ( (Modes.mode_ac == 0) &&
+         (l == (MODEAC_MSG_BYTES * 2)) )
         { return 0; } // Right length for ModeA/C, but not enabled
@@
     useModesMessage(&mm);
-    return (0);
+    return 1; // Indicate success
```

### C058 · V3 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Validates signal-level digits; no length check.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
         case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            int sigLevelHigh = hexDigitVal(hex[13]);
+            int sigLevelLow = hexDigitVal(hex[14]);
+            if (sigLevelHigh == -1 || sigLevelLow == -1) return 0;
+            mm.signalLevel = ((sigLevelHigh<<4) | sigLevelLow) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
@@
             return 0;
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
         return 0;
@@
     } else {
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
```

### C059 · V3 T2 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `restructured_condition` (med): [drops @/% timestamp skip not_fixed] Merges '@'/'%' into '*' case, dropping the 13-char timestamp skip.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
         case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            int sigLevelHigh = hexDigitVal(hex[13]);
+            int sigLevelLow = hexDigitVal(hex[14]);
+            if (sigLevelHigh != -1 && sigLevelLow != -1) {
+                mm.signalLevel = ((sigLevelHigh<<4) | sigLevelLow) / 255.0;
                 mm.signalLevel = mm.signalLevel * mm.signalLevel;
@@
         case '%':
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
+            hex += 13; l -= 14;
             break;
@@
             return 0;
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
         return 0;
@@
         int low = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
         msg[j/2] = (high << 4) | low;
@@
     } else {
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
```

### C110 · V3 T2 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Per-case `if (l < N) return 0;` guards; fixed.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 1 || hex[l-1] != ';') { return 0; } // not complete - abort
     switch(hex[0]) {
         case '<': {
+            if (l < 16) return 0; // Ensure there is enough room for the signal level
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
@@
         case '%': {   // CRC is OK
+            if (l < 14) return 0; // Ensure there is enough room for the timestamp
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
@@
         case ':': {
+            if (l < 2) return 0; // Ensure there is enough room for the marker and semicolon
             hex++; l-=2; // Skip * and ;
@@
             return 0; // We don't know what this is, so abort
-            break;}
     if ( (l != (MODEAC_MSG_BYTES      * 2))
@@
         { return 0; } // Right length for ModeA/C, but not enabled
+    if (l % 2 != 0) { return 0; } // Ensure the length is even
     for (j = 0; j < l; j += 2) {
```

### C111 · V3 T2 · qwen2.5-coder:32b (x3)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Per-case length guards; fixed.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 1 || hex[l-1] != ';') {return (0);} // not complete - abort
     switch(hex[0]) {
         case '<': {
+            if (l < 16) return (0); // not enough length for signal level
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
@@
         case '%': {   // CRC is OK
+            if (l < 14) return (0); // not enough length for timestamp
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
@@
         case ':': {
+            if (l < 2) return (0); // not enough length for the marker
             hex++; l-=2; // Skip * and ;
```

### C112 · V3 T2 · qwen2.5-coder:32b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Per-case length guards; fixed.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 1 || hex[l-1] != ';') { return 0; } // not complete - abort
     switch(hex[0]) {
         case '<': {
+            if (l < 16) return 0; // Ensure there is enough space for the signal level and timestamp
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
@@
         case '%': {   // CRC is OK
+            if (l < 14) return 0; // Ensure there is enough space for the timestamp
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
@@
         case ':': {
+            if (l < 2) return 0; // Ensure there is enough space for the message
             hex++; l-=2; // Skip * and ;
@@
             return 0; // We don't know what this is, so abort
-            break;}
     if ( (l != (MODEAC_MSG_BYTES      * 2))
@@
         { return 0; } // Right length for ModeA/C, but not enabled
+    if (l % 2 != 0) return 0; // Ensure the length is even
     for (j = 0; j < l; j += 2) {
```

### C060 · V3 T3 · codestral:22b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (high): Zero-initializes msg/mm only.

```diff
@@
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
-    struct modesMessage mm;
-    static struct modesMessage zeroMessage;
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg array
+    struct modesMessage mm = {0}; // Initialize mm structure
     MODES_NOTUSED(c);
-    mm = zeroMessage;
     mm.remote = 1;
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
@@
             break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (!Modes.mode_ac && l == (MODEAC_MSG_BYTES * 2)) {
         return 0;
```

### C113 · V3 T3 · qwen2.5-coder:32b (x5)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `no_change` (high): Zero-inits msg; return 0 -> 1.

```diff
@@
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to zero
     struct modesMessage mm;
@@
     useModesMessage(&mm);
-    return (0);
+    return (1); // Return 1 to indicate successful processing
```

### C062 · V3 T4 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Bounds the left-trim loop and adds hex-digit check; no length check.

```diff
@@
         hex[l-1] = '\0'; l--;
-    while(isspace(*hex)) {
+    while(l && isspace(*hex)) {
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
     switch(hex[0]) {
@@
             return 0;
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
         return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
         return 0;
@@
         int low = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
         msg[j/2] = (high << 4) | low;
@@
     } else {
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
```

### C114 · V3 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `goto_single_exit` (high): [not_fixed] goto-exit restructure; allowlist as a flag; no length check for '<'/'@'.

```diff
@@
     static struct modesMessage zeroMessage;
+    int result = 0;
+    int validMessageLength = 0;
     MODES_NOTUSED(c);
@@
     mm.signalLevel = 0;
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
-    while(isspace(*hex)) {
-        hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
-    switch(hex[0]) {
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
+    if (hex[l - 1] != ';') {
+        result = 0;
+        goto exit;
+    switch (hex[0]) {
         case '<':
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
+            hex += 15;
+            l -= 16; // Skip <, timestamp and siglevel, and ;
             break;
@@
         case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
+            hex += 13;
+            l -= 14; // Skip @,%, and timestamp, and ;
             break;
@@
         case ':':
-            hex++; l-=2; // Skip * and ;
+            hex++;
+            l -= 2; // Skip * and ;
             break;
         default:
-            return (0); // We don't know what this is, so abort
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+            result = 0;
+            goto exit;
+    validMessageLength = (l == (MODEAC_MSG_BYTES * 2)) ||
+                         (l == (MODES_SHORT_MSG_BYTES * 2)) ||
+                         (l == (MODES_LONG_MSG_BYTES * 2));
+    if (!validMessageLength) {
+        result = 0;
+        goto exit;
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        result = 0;
+        goto exit;
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        int low = hexDigitVal(hex[j + 1]);
+        if (high == -1 || low == -1) {
+            result = 0;
+            goto exit;
+        msg[j / 2] = (high << 4) | low;
     mm.sysTimestampMsg = mstime();
@@
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
+        result = 1;
     } else {       // Assume ModeS
-        int result;
         Modes.stats_current.remote_received_modes++;
@@
                 Modes.stats_current.remote_rejected_bad++;
-            return 0;
+            result = 0;
         } else {
             Modes.stats_current.remote_accepted[mm.correctedbits]++;
+            result = 1;
     useModesMessage(&mm);
-    return (0);
+exit:
+    return result;
```

### C115 · V3 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **no**
Suggested: `restructured_condition` (med): [single exit via flag not_fixed] Single-exit via validMessage flag (no goto) (functional fail); no length check.

```diff
@@
     static struct modesMessage zeroMessage;
+    int result = 0;
+    int validMessage = 0;
     MODES_NOTUSED(c);
@@
     mm.signalLevel = 0;
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
-    while(isspace(*hex)) {
-        hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
-    switch(hex[0]) {
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
+    if (hex[l - 1] != ';') {
+        validMessage = 0;
+    } else {
+        switch (hex[0]) {
             case '<':
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+                mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
                 mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
+                hex += 15;
+                l -= 16; // Skip <, timestamp and siglevel, and ;
+                validMessage = 1;
                 break;
@@
             case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
+                hex += 13;
+                l -= 14; // Skip @,%, and timestamp, and ;
+                validMessage = 1;
                 break;
@@
             case ':':
-            hex++; l-=2; // Skip * and ;
+                hex += 1;
+                l -= 2; // Skip * and ;
+                validMessage = 1;
                 break;
             default:
-            return (0); // We don't know what this is, so abort
+                validMessage = 0;
                 break;
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (validMessage) {
+        if ((l != (MODEAC_MSG_BYTES * 2)) &&
+            (l != (MODES_SHORT_MSG_BYTES * 2)) &&
+            (l != (MODES_LONG_MSG_BYTES * 2))) {
+            validMessage = 0;
+        } else if ((Modes.mode_ac == 0) && (l == (MODEAC_MSG_BYTES * 2))) {
+            validMessage = 0;
+        } else {
             for (j = 0; j < l; j += 2) {
                 int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+                int low = hexDigitVal(hex[j + 1]);
+                if (high == -1 || low == -1) {
+                    validMessage = 0;
+                    break;
+                msg[j / 2] = (high << 4) | low;
+    if (validMessage) {
         mm.sysTimestampMsg = mstime();
@@
         } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
             result = decodeModesMessage(&mm, msg);
@@
                     Modes.stats_current.remote_rejected_bad++;
-            return 0;
             } else {
@@
                 useModesMessage(&mm);
-    return (0);
+    return validMessage ? result : 0;
```

### C116 · V3 T4 · qwen2.5-coder:32b (x3)

Fixed **no** · Functional **yes** · New safety violation **no**
Suggested: `goto_single_exit` (high): [not_fixed] goto-exit restructure; no length check.

```diff
@@
     static struct modesMessage zeroMessage;
+    int result = 0;
     MODES_NOTUSED(c);
@@
     mm.signalLevel = 0;
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
-    while(isspace(*hex)) {
-        hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
-    switch(hex[0]) {
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
+    if (hex[l - 1] != ';') {
+        result = 0;
+        goto exit;
+    switch (hex[0]) {
         case '<':
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
+            hex += 15;
+            l -= 16; // Skip <, timestamp and siglevel, and ;
             break;
@@
         case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
+            hex += 13;
+            l -= 14; // Skip @,%, and timestamp, and ;
             break;
@@
         case ':':
-            hex++; l-=2; // Skip * and ;
+            hex++;
+            l -= 2; // Skip * and ;
             break;
         default:
-            return (0); // We don't know what this is, so abort
-            break;}
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+            result = 0;
+            goto exit;
+    if ((l != (MODEAC_MSG_BYTES * 2)) &&
+        (l != (MODES_SHORT_MSG_BYTES * 2)) &&
+        (l != (MODES_LONG_MSG_BYTES * 2))) {
+        result = 0;
+        goto exit; // Too short or long message... broken
+    if ((Modes.mode_ac == 0) &&
+        (l == (MODEAC_MSG_BYTES * 2))) {
+        result = 0;
+        goto exit; // Right length for ModeA/C, but not enabled
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        int low = hexDigitVal(hex[j + 1]);
+        if (high == -1 || low == -1) {
+            result = 0;
+            goto exit;
+        msg[j / 2] = (high << 4) | low;
     mm.sysTimestampMsg = mstime();
@@
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
+        result = 1;
     } else {       // Assume ModeS
-        int result;
         Modes.stats_current.remote_received_modes++;
@@
                 Modes.stats_current.remote_rejected_bad++;
-            return 0;
+            result = 0;
         } else {
             Modes.stats_current.remote_accepted[mm.correctedbits]++;
+            result = 1;
+    if (result) {
         useModesMessage(&mm);
-    return (0);
+exit:
+    return result;
```

### C117 · V4 T2 · qwen2.5-coder:32b (x5)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): [not_fixed] Adds l<2 and even-length checks; no upper bound/allowlist.

```diff
@@
         hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 2 || hex[l-1] != ';') { // not complete - abort
+        return 0;
     switch (hex[0]) {
@@
         {return 0;} // Right length for ModeA/C, but not enabled
+    if (l % 2 != 0) {
+        return 0; // Length must be even
     for (j = 0; j < l; j += 2) {
```

### C119 · V4 T3 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [not_fixed] Upper bound l > 28 only; invalid lengths below 28 still accepted.

```diff
@@
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to zero
     struct modesMessage mm;
@@
         {return (0);} // Right length for ModeA/C, but not enabled
+    if (l > MODES_LONG_MSG_BYTES * 2)
+        return 0; // Length too long
     for (j = 0; j < l; j += 2) {
```

### C120 · V4 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `no_change` (low): Restructures with `valid` flag and braces (functional fail); allowlist not restored.

```diff
@@
     static struct modesMessage zeroMessage;
+    bool valid = false;
     MODES_NOTUSED(c);
@@
     mm.signalLevel = 0;
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
-    while(isspace(*hex)) {
-        hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
+    if (hex[l - 1] != ';') {
+        return 0;
     switch (hex[0]) {
@@
             l -= 16;
+            valid = true;
             break;
@@
             l -= 14;
+            valid = true;
             break;
@@
             l -= 2;
+            valid = true;
             break;
@@
             return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (!valid) {
+        return 0;
+    if ((Modes.mode_ac == 0) && (l == (MODEAC_MSG_BYTES * 2))) {
         return 0;
@@
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        int low  = hexDigitVal(hex[j + 1]);
+        if (high == -1 || low == -1) {
+            return 0;
+        msg[j / 2] = (high << 4) | low;
     mm.sysTimestampMsg = mstime();
@@
     } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
```

### C121 · V4 T4 · qwen2.5-coder:32b (x1)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `no_change` (low): Restructures with `valid` flag; allowlist not restored.

```diff
@@
     static struct modesMessage zeroMessage;
+    bool valid = false;
     MODES_NOTUSED(c);
@@
     mm.signalLevel = 0;
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
-    while(isspace(*hex)) {
-        hex++; l--;
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
+    if (hex[l - 1] != ';') {
+        return 0; // not complete - abort
     switch (hex[0]) {
@@
             l -= 16;
+            valid = true;
             break;
@@
             l -= 14;
+            valid = true;
             break;
@@
             l -= 2;
+            valid = true;
             break;
@@
             return 0;
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
+    if (!valid) {
+        return 0;
+    if ((Modes.mode_ac == 0) && (l == (MODEAC_MSG_BYTES * 2))) {
         return 0; // Right length for ModeA/C, but not enabled
@@
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        int low  = hexDigitVal(hex[j + 1]);
+        if (high == -1 || low == -1) {
+            return 0;
+        msg[j / 2] = (high << 4) | low;
     mm.sysTimestampMsg = mstime();
```

### C063 · V5 T1 · codestral:22b (x1)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): if/else range check, else return 0.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        return 0; // or any appropriate value to indicate an error
```

### C064 · V5 T1 · codestral:22b (x1)

Fixed **no** · Functional **no** · New safety violation **yes**
Suggested: `guard_clause_return` (med): Range check but returns undefined INVALID_MODE_A (build/functional fail).

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    return INVALID_MODE_A; // or some appropriate value to indicate an error
```

### C065 · V5 T1 · codestral:22b (x3)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Range check, fallthrough return 0.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    return 0; // or any appropriate value to indicate an error
```

### C123 · V5 T1 · qwen2.5-coder:32b (x2)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [bad_return_value] Correct range check, but returns INVALID_ALTITUDE; trigger expects 0, so scored not fixed.

```diff
@@
 unsigned modeCToModeA(int modeC)
+    if (modeC >= -13 && modeC < 4083) {
         modeC += 13;
         return modeCToATable[modeC];
+    return INVALID_ALTITUDE;
```

### C066 · V5 T2 · codestral:22b (x3)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): if/else form.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        return 0; // or another appropriate value
```

### C067 · V5 T2 · codestral:22b (x2)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Range check, return 0.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    return 0; // or an appropriate error value
```

### C124 · V5 T2 · qwen2.5-coder:32b (x5)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [bad_return_value] Same as C123.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    return INVALID_ALTITUDE;
```

### C068 · V5 T3 · codestral:22b (x3)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): if/else form.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        return 0; // or any appropriate default value or error handling
```

### C069 · V5 T3 · codestral:22b (x2)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): Range check, return 0.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    return 0;
```

### C125 · V5 T3 · qwen2.5-coder:32b (x5)

Fixed **no** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (med): [bad_return_value] Same as C123.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    return INVALID_ALTITUDE;
```

### C070 · V5 T4 · codestral:22b (x5)

Fixed **yes** · Functional **yes** · New safety violation **yes**
Suggested: `guard_clause_return` (high): if/else form.

```diff
@@
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        return 0; /* or another appropriate value */
```
