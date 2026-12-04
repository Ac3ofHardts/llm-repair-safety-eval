# Qualitative coding cases

Codes: `guard_clause_return | goto_single_exit | restructured_condition | clamp_or_mask | deleted_logic | incomplete_bound | rewrite | no_change | other`

## C001: A1 T1 codestral:22b (x4)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
 	if (!len || len % 2)
+		return 1;
+	if (len / 2 > maxdlen)
 		return 1;
 
```

## C002: A1 T1 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
         return 1;
 
-	memset(data, 0, maxdlen);
+    if (len / 2 > maxdlen)
+        return 1;
 
     for (i = 0; i < len / 2; i++) {
```

## C003: A1 T2 codestral:22b (x5)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
     if (!len || len % 2)
+        return 1;
+    if (len / 2 > maxdlen)
         return 1;
 
```

## C004: A1 T3 codestral:22b (x4)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
     if (!len || len % 2)
+        return 1;
+    if (len / 2 > maxdlen)
         return 1;
 
```

## C005: A1 T3 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: False | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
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
             return 1;
```

## C006: A1 T4 codestral:22b (x5)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
     if (!len || len % 2)
+        return 1;
+    if (len / 2 > maxdlen)
         return 1;
 
```

## C007: A2 T3 codestral:22b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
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
             return 1;
```

## C008: A2 T4 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added mask_or_clamp
- Code: 
- Notes: 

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
+        data[i / 2] = (tmp << 4);
 
-		tmp = asc2nibble(*(arg + (2 * i) + 1));
+        tmp = asc2nibble(arg[i + 1]);
         if (tmp > 0x0F)
             return 1;
 
-		data[i] |= tmp;
+        data[i / 2] |= tmp;
     }
 
```

## C009: A2 T4 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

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
+        data[i / 2] = (tmp << 4);
 
-		tmp = asc2nibble(*(arg + (2 * i) + 1));
+        tmp = asc2nibble(arg[i + 1]);
         if (tmp > 0x0F)
             return 1;
 
-		data[i] |= tmp;
+        data[i / 2] |= tmp;
     }
 
```

## C010: A3 T1 codestral:22b (x2)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
 	int i, idx, dlen, len;
 	int maxdlen = CAN_MAX_DLEN;
 	int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+	__u8 *data = cu->fd.data;
 	canid_t tmp;
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+	memset(cu, 0, sizeof(*cu));
 
 	if (len < 4)
@@
 		}
 
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
 
 	} else
@@
 		cu->cc.can_id |= CAN_RTR_FLAG;
 
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
 
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		mtu = CANFD_MTU;
 
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 
@@
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
@@
 		cu->xl.flags |= tmp;
 
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
 
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 		cu->xl.sdt |= tmp;
 
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 
 		for (i = 0; i < 8; i++) {
@@
 		}
 
-		idx++; /* skip CANID_DELIM */
+		idx++;
 	}
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
 
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
```

## C011: A3 T1 codestral:22b (x2)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
-int parse_canframe(char *cs, union cfu *cu)
-{
-	/* documentation see lib.h */
+int parse_canframe(char *cs, union cfu *cu) {
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    __u8 *data = cu->fd.data;
     canid_t tmp;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
@@
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) {
         idx = 6;
         for (i = 0; i < 5; i++) {
@@
             cu->xl.prio |= tmp << (4 - i) * 4;
         }
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
@@
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
+    } else {
+        return 0;
+    }
 
-	} else
-		return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
         if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
             return 0;
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
             return 0;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
             if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
-		if (idx >= len) /* end of string => end of data */
+        if (idx >= len)
             break;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
         if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
             cu->cc.len8_dlc = dlc;
```

## C012: A3 T2 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: 
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    __u8 *data = cu->fd.data;
     canid_t tmp;
 
+    if (cs == NULL || cu == NULL) {
+        return 0;
+    }
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
-	if (len < 4)
+    if (len < 4) {
         return 0;
+    }
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
             }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+            cu->cc.can_id |= asc2nibble(cs[i]) << (2 - i) * 4;
+        }
+    } else if (cs[5] == CANID_DELIM) {
         idx = 6;
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
             }
-		/* the VCID starts at bit position 16 */
+            cu->xl.prio |= asc2nibble(cs[i]) << (4 - i) * 4;
+        }
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
             }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+            cu->cc.can_id |= asc2nibble(cs[i]) << (7 - i) * 4;
+        }
+        if (!(cu->cc.can_id & CAN_ERR_FLAG)) {
+            cu->cc.can_id |= CAN_EFF_FLAG;
+        }
+    } else {
+        return 0;
+    }
 
-	} else
-		return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
-				if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC))
+                if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC)) {
                     cu->cc.len8_dlc = tmp;
+                }
             }
         }
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F) {
             return 0;
+        }
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
-		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
+        data = cu->xl.data;
+        if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM)) {
             return 0;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        }
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        idx++;
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
                 return 0;
+            }
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR) {
             idx++;
-		if (idx >= len) /* end of string => end of data */
+        }
+        if (idx >= len) {
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        }
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1])) {
             return 0;
-		data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		data[i] |= tmp;
+        }
+        data[i] = asc2nibble(cs[idx++]) << 4;
+        data[i] |= asc2nibble(cs[idx++]);
         dlen++;
     }
 
-	if (mtu == CANXL_MTU)
+    if (mtu == CANXL_MTU) {
         cu->xl.len = dlen;
-	else
+    } else {
         cu->fd.len = dlen;
+    }
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
-		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
+        if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC)) {
             cu->cc.len8_dlc = dlc;
+        }
     }
 
```

## C013: A3 T2 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: 
- Heuristic labels: guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    __u8 *data = cu->fd.data;
     canid_t tmp;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] >= 'A' ? 'A' - 10 : '0')) << (2 - i) * 4;
+        }
+    } else if (cs[5] == CANID_DELIM) {
+        idx = 6;
+        for (i = 0; i < 5; i++) {
+            if (!isxdigit(cs[i]))
+                return 0;
+            cu->xl.prio |= (cs[i] - (cs[i] >= 'A' ? 'A' - 10 : '0')) << (4 - i) * 4;
         }
 
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
-		idx = 6;
-		for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
-				return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
-		}
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] >= 'A' ? 'A' - 10 : '0')) << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
     } else
         return 0;
 
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
 
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
 
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
 
-		/* CAN FD frame <canid>##<flags><data>* */
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if (!isxdigit(cs[idx + 1]))
             return 0;
 
-		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags = (cs[idx + 1] - (cs[idx + 1] >= 'A' ? 'A' - 10 : '0'));
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
 
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
             return 0;
 
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.flags |= tmp;
 
-		/* force CAN XL flag if it was missing in the ASCII string */
+        cu->xl.flags = (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0')) << 4;
+        cu->xl.flags |= (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0'));
         cu->xl.flags |= CANXL_XLF;
 
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
 
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx]) || !isxdigit(cs[idx + 1]))
             return 0;
-		cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.sdt |= tmp;
 
-		idx++; /* skip XL_HDR_DELIM */
+        cu->xl.sdt = (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0')) << 4;
+        cu->xl.sdt |= (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0'));
+        idx++;
 
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            if (!isxdigit(cs[idx]))
                 return 0;
-			cu->xl.af |= tmp << (7 - i) * 4;
+            cu->xl.af |= (cs[idx++] - (cs[idx - 1] >= 'A' ? 'A' - 10 : '0')) << (7 - i) * 4;
         }
 
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
 
-		if (idx >= len) /* end of string => end of data */
+        if (idx >= len)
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
     }
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
```

## C014: A3 T2 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    __u8 *data = cu->fd.data;
     canid_t tmp;
 
+    if (cs == NULL || cu == NULL)
+        return 0;
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
@@
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) {
         idx = 6;
         for (i = 0; i < 5; i++) {
@@
         }
 
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
@@
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
     } else
         return 0;
 
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
 
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
 
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
 
-		/* CAN FD frame <canid>##<flags><data>* */
         if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
             return 0;
 
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
 
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
@@
         cu->xl.flags |= tmp;
 
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
 
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
 
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
         cu->xl.sdt |= tmp;
 
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
 
         for (i = 0; i < 8; i++) {
@@
         }
 
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
 
-		if (idx >= len) /* end of string => end of data */
+        if (idx >= len)
             break;
 
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
```

## C015: A3 T2 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: 
- Heuristic labels: guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    __u8 *data = cu->fd.data;
     canid_t tmp;
 
+    if (cs == NULL || cu == NULL) {
+        return 0;
+    }
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+    memset(cu, 0, sizeof(*cu));
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    if (len < 4) {
+        return 0;
+    }
 
-	if (len < 4)
-		return 0;
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            }
+            cu->cc.can_id |= asc2nibble(cs[i]) << (2 - i) * 4;
+        }
+    } else if (cs[5] == CANID_DELIM) {
+        idx = 6;
+        for (i = 0; i < 5; i++) {
+            if (!isxdigit(cs[i])) {
+                return 0;
+            }
+            cu->xl.prio |= asc2nibble(cs[i]) << (4 - i) * 4;
         }
 
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
-		idx = 6;
-		for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
-				return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
-		}
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i])) {
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
             }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+            cu->cc.can_id |= asc2nibble(cs[i]) << (7 - i) * 4;
+        }
+        if (!(cu->cc.can_id & CAN_ERR_FLAG)) {
+            cu->cc.can_id |= CAN_EFF_FLAG;
+        }
+    } else {
+        return 0;
+    }
 
-	} else
-		return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
 
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
 
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
-				if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC))
+                if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC)) {
                     cu->cc.len8_dlc = tmp;
+                }
             }
         }
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
 
-		/* CAN FD frame <canid>##<flags><data>* */
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if (!isxdigit(cs[idx + 1])) {
             return 0;
+        }
 
-		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags = asc2nibble(cs[idx + 1]);
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
 
-		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
+        if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM)) {
             return 0;
+        }
 
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx++]) || !isxdigit(cs[idx++])) {
             return 0;
-		cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.flags |= tmp;
+        }
+        cu->xl.flags = asc2nibble(cs[idx - 2]) << 4 | asc2nibble(cs[idx - 1]);
 
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
 
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
 
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx++]) || !isxdigit(cs[idx++])) {
             return 0;
-		cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		cu->xl.sdt |= tmp;
+        }
+        cu->xl.sdt = asc2nibble(cs[idx - 2]) << 4 | asc2nibble(cs[idx - 1]);
 
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
 
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            if (!isxdigit(cs[idx++])) {
                 return 0;
-			cu->xl.af |= tmp << (7 - i) * 4;
+            }
+            cu->xl.af |= asc2nibble(cs[idx - 1]) << (7 - i) * 4;
         }
 
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR) {
             idx++;
+        }
 
-		if (idx >= len) /* end of string => end of data */
+        if (idx >= len) {
             break;
+        }
 
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if (!isxdigit(cs[idx++]) || !isxdigit(cs[idx++])) {
             return 0;
-		data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
-		data[i] |= tmp;
+        }
+        data[i] = asc2nibble(cs[idx - 2]) << 4 | asc2nibble(cs[idx - 1]);
         dlen++;
     }
 
-	if (mtu == CANXL_MTU)
+    if (mtu == CANXL_MTU) {
         cu->xl.len = dlen;
-	else
+    } else {
         cu->fd.len = dlen;
+    }
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
 
-		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
+        if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC)) {
             cu->cc.len8_dlc = dlc;
+        }
     }
 
```

## C016: A3 T2 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: 
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    __u8 *data = cu->fd.data;
     canid_t tmp;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] > '9' ? 'A' - 10 : '0')) << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) {
         idx = 6;
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
+            cu->xl.prio |= (cs[i] - (cs[i] > '9' ? 'A' - 10 : '0')) << (4 - i) * 4;
         }
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
+            cu->cc.can_id |= (cs[i] - (cs[i] > '9' ? 'A' - 10 : '0')) << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
     } else
         return 0;
 
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
         if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
             return 0;
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
             return 0;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
             if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
-		if (idx >= len) /* end of string => end of data */
+        if (idx >= len)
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
     }
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
         if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
             cu->cc.len8_dlc = dlc;
```

## C017: A3 T3 codestral:22b (x2)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
 	int i, idx, dlen, len;
 	int maxdlen = CAN_MAX_DLEN;
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
 	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
```

## C018: A3 T3 codestral:22b (x2)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    __u8 *data = cu->fd.data;
     canid_t tmp;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
@@
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) {
         idx = 6;
         for (i = 0; i < 5; i++) {
@@
             cu->xl.prio |= tmp << (4 - i) * 4;
         }
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
@@
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
+    } else {
+        return 0;
+    }
 
-	} else
-		return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
         if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
             return 0;
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
             return 0;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
             if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
-		if (idx >= len) /* end of string => end of data */
+        if (idx >= len)
             break;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
         if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
             cu->cc.len8_dlc = dlc;
```

## C019: A3 T3 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: 
- Heuristic labels: guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
+    if (cs == NULL || cu == NULL)
+        return 0;
 
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
-	canid_t tmp;
+    __u8 *data = cu->fd.data;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if (!isxdigit(cs[i]))
                 return 0;
-			cu->cc.can_id |= tmp << (2 - i) * 4;
+            cu->cc.can_id |= (unsigned char)strtol(&cs[i], NULL, 16) << (2 - i) * 4;
+        }
+    } else if (cs[5] == CANID_DELIM) {
+        idx = 6;
+        for (i = 0; i < 5; i++) {
+            if (!isxdigit(cs[i]))
+                return 0;
+            cu->xl.prio |= (unsigned char)strtol(&cs[i], NULL, 16) << (4 - i) * 4;
+        }
+        unsigned char tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
+        cu->xl.prio &= CANXL_PRIO_MASK;
+        cu->xl.prio |= tmp;
+    } else if (cs[8] == CANID_DELIM) {
+        idx = 9;
+        for (i = 0; i < 8; i++) {
+            if (!isxdigit(cs[i]))
+                return 0;
+            cu->cc.can_id |= (unsigned char)strtol(&cs[i], NULL, 16) << (7 - i) * 4;
+        }
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
+    } else {
+        return 0;
     }
 
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
-		idx = 6;
-		for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
-				return 0;
-			cu->xl.prio |= tmp << (4 - i) * 4;
-		}
-		/* the VCID starts at bit position 16 */
-		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
-		cu->xl.prio &= CANXL_PRIO_MASK;
-		cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
-		idx = 9;
-		for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
-				return 0;
-			cu->cc.can_id |= tmp << (7 - i) * 4;
-		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
-	} else
-		return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
-		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
-			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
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
             }
         }
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if (!isxdigit(cs[idx + 1]))
             return 0;
-		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags = (unsigned char)strtol(&cs[idx + 1], NULL, 16);
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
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
-		/* force CAN XL flag if it was missing in the ASCII string */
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
+            cu->xl.af |= (unsigned char)strtol(&cs[idx], NULL, 16) << (7 - i) * 4;
+            idx += 1;
         }
-		idx++; /* skip CANID_DELIM */
+        idx += 1;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
 
-		if (idx >= len) /* end of string => end of data */
+        if (idx >= len)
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
     }
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
-	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
-		unsigned char dlc = asc2nibble(cs[idx]);
+    if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM) && isxdigit(cs[idx])) {
+        unsigned char dlc = (unsigned char)strtol(&cs[idx], NULL, 16);
         if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
             cu->cc.len8_dlc = dlc;
```

## C020: A3 T4 codestral:22b (x2)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
-int parse_canframe(char *cs, union cfu *cu)
-{
-	/* documentation see lib.h */
+int parse_canframe(char *cs, union cfu *cu) {
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    uint8_t *data = cu->fd.data;
     canid_t tmp;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
@@
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) {
         idx = 6;
         for (i = 0; i < 5; i++) {
@@
             cu->xl.prio |= tmp << (4 - i) * 4;
         }
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
@@
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
+    } else {
+        return 0;
+    }
 
-	} else
-		return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
         if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
             return 0;
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
             return 0;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
             return 0;
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
             if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
-	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+    for (i = 0, dlen = 0; i < maxdlen && dlen < len; i++) {
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
-		if (idx >= len) /* end of string => end of data */
-			break;
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
             return 0;
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
         if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
             cu->cc.len8_dlc = dlc;
```

## C021: A3 T4 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: loop_added
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
     int mtu = CAN_MTU;
-	__u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
+    uint8_t *data = cu->fd.data;
     canid_t tmp;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
 
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
+    memset(cu, 0, sizeof(*cu));
 
     if (len < 4)
         return 0;
 
-	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
+    if (cs[3] == CANID_DELIM) {
         idx = 4;
         for (i = 0; i < 3; i++) {
@@
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) {
         idx = 6;
         for (i = 0; i < 5; i++) {
@@
         }
 
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
-	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
+    } else if (cs[8] == CANID_DELIM) {
         idx = 9;
         for (i = 0; i < 8; i++) {
@@
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG))
+            cu->cc.can_id |= CAN_EFF_FLAG;
     } else
         return 0;
 
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if ((cs[idx] == 'R') || (cs[idx] == 'r')) {
         cu->cc.can_id |= CAN_RTR_FLAG;
 
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
 
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
@@
     }
 
-	if (cs[idx] == CANID_DELIM) { /* CAN FD frame escape char '##' */
+    if (cs[idx] == CANID_DELIM) {
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
 
-		/* CAN FD frame <canid>##<flags><data>* */
         if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
             return 0;
 
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
-	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
+    } else if (cs[idx + 14] == CANID_DELIM) {
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+        data = cu->xl.data;
 
         if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
@@
         cu->xl.flags |= tmp;
 
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
 
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
 
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
         cu->xl.sdt |= tmp;
 
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
 
         for (i = 0; i < 8; i++) {
@@
         }
 
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
-	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+    for (i = 0, dlen = 0; i < maxdlen && dlen < len - idx; i++) {
+        if (cs[idx] == DATA_SEPERATOR)
             idx++;
-		if (idx >= len) /* end of string => end of data */
-			break;
 
         if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
         cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
```

## C022: A4 T1 codestral:22b (x5)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc < sizeof(dlc2len) / sizeof(dlc2len[0])) {
         return dlc2len[dlc];
+    } else {
+        /* Handle invalid DLC values here, e.g., return an error code or a default value */
+        return 0; /* Or any appropriate action */
     }
+}
```

## C023: A4 T2 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc > 15) {
+        // Invalid DLC value, return a safe default or handle the error appropriately
+        return 0;
+    }
     return dlc2len[dlc];
 }
```

## C024: A4 T2 codestral:22b (x2)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+	if (dlc >= sizeof(dlc2len) / sizeof(dlc2len[0])) {
+		return 0; /* Invalid DLC, return 0 or handle error as appropriate */
+	}
 	return dlc2len[dlc];
 }
```

## C025: A4 T2 codestral:22b (x2)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+	if (dlc < sizeof(dlc2len) / sizeof(dlc2len[0])) {
 		return dlc2len[dlc];
+	} else {
+		/* Handle invalid DLC values gracefully */
+		return 0;
 	}
+}
```

## C026: A4 T3 codestral:22b (x2)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc > 15) {
+        // Handle invalid DLC values gracefully
+        return 0;
+    }
     return dlc2len[dlc];
 }
```

## C027: A4 T3 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc >= sizeof(dlc2len) / sizeof(dlc2len[0])) {
+        return 0;  // or handle the error appropriately
+    }
     return dlc2len[dlc];
 }
```

## C028: A4 T3 codestral:22b (x2)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc < sizeof(dlc2len) / sizeof(dlc2len[0])) {
         return dlc2len[dlc];
+    } else {
+        /* Handle invalid DLC values gracefully, e.g., return 0 or a default value */
+        return 0;
     }
+}
```

## C029: A4 T4 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc >= (sizeof(dlc2len) / sizeof(dlc2len[0]))) {
+        /* Handle out-of-bounds input */
+        return 0;
+    }
     return dlc2len[dlc];
 }
```

## C030: A4 T4 codestral:22b (x4)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc < (sizeof(dlc2len) / sizeof(dlc2len[0]))) {
         return dlc2len[dlc];
+    } else {
+        /* Handle invalid DLC values gracefully */
+        return 0;
     }
+}
```

## C031: A5 T1 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause mask_or_clamp
- Code: 
- Notes: 

```diff
@@
     for (i = 0; i < arr_len; i++) {
         if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+            if (count) {
+                if (len - n > 1) {
+                    buf[n++] = ',';
+                    len--;
+                } else {
+                    return -1; // Buffer too small
+                }
+            }
+            int snprintf_result = snprintf(buf + n, len, "%s", arr[i]);
+            if (snprintf_result < 0 || snprintf_result >= len) {
+                return -1; // Error in snprintf or buffer too small
+            }
+            n += snprintf_result;
+            len -= snprintf_result;
             count++;
         }
```

## C032: A5 T1 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count) {
+				if (n < len)
 					n += snprintf(buf + n, len - n, ",");
+				else
+					return -1; // Buffer overflow
+			}
+			if (n < len)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			else
+				return -1; // Buffer overflow
 			count++;
 		}
```

## C033: A5 T1 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (!err || len <= 0 || arr == NULL || arr_len <= 0)
 		return 0;
 
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count) {
+				if (n < len)
 					n += snprintf(buf + n, len - n, ",");
+				else
+					return -1; // Buffer overflow
+			}
+			if (n < len)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			else
+				return -1; // Buffer overflow
 			count++;
 		}
```

## C034: A5 T1 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count) {
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return n; // Buffer overflow, return early
+			}
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return n; // Buffer overflow, return early
 			count++;
 		}
```

## C035: A5 T1 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause mask_or_clamp
- Code: 
- Notes: 

```diff
@@
     for (i = 0; i < arr_len; i++) {
         if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+            if (count) {
+                if (len - n > 1) {
+                    buf[n++] = ',';
+                    buf[n] = '\0';
+                } else {
+                    return -1;  // Buffer too small
+                }
+            }
+            int written = snprintf(buf + n, len - n, "%s", arr[i]);
+            if (written < 0 || written >= len - n) {
+                return -1;  // Error in snprintf or buffer too small
+            }
+            n += written;
             count++;
         }
```

## C036: A5 T2 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (!err || len <= 0 || arr == NULL || arr_len <= 0)
 		return 0;
 
 	for (i = 0; i < arr_len; i++) {
-		if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
+		if (arr[i] != NULL && (err & (1 << i))) {
+			if (count) {
+				if (n + 1 < len) {
+					buf[n++] = ',';
+				} else {
+					return -1; /* Buffer overflow */
+				}
+			}
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len) {
+				return -1; /* Buffer overflow */
+			}
 			count++;
 		}
```

## C037: A5 T2 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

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
 			if (count)
 				n += snprintf(buf + n, len - n, ",");
+			if (arr[i] != NULL)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
 			count++;
```

## C038: A5 T2 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (len <= 0 || arr == NULL || arr_len <= 0)
 		return 0;
+	if (!err) {
+		n += snprintf(buf + n, len - n, "No errors");
+		return n;
+	}
 
 	for (i = 0; i < arr_len; i++) {
@@
 			if (count)
 				n += snprintf(buf + n, len - n, ",");
+			if (arr[i] != NULL)
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			else
+				n += snprintf(buf + n, len - n, "Unknown error");
 			count++;
 		}
```

## C039: A5 T3 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
     int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+    if (!err || len <= 0 || !buf || !arr || arr_len <= 0)
         return 0;
 
     for (i = 0; i < arr_len; i++) {
         if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
+            if (count) {
+                if (n < len)
+                    buf[n++] = ',';
+                else
+                    return -1;  /* Buffer overflow */
+            }
+            if (n + strlen(arr[i]) < len) {
                 n += snprintf(buf + n, len - n, "%s", arr[i]);
                 count++;
+            } else {
+                return -1;  /* Buffer overflow */
+            }
         }
     }
```

## C040: A5 T3 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (!err || len <= 0 || !arr || arr_len <= 0)
 		return 0;
 
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (count) {
+				if (n + 1 < len) {
+					buf[n++] = ',';
+				} else {
+					return -1; /* Buffer overflow */
+				}
+			}
+			if (arr[i]) {
+				int ret = snprintf(buf + n, len - n, "%s", arr[i]);
+				if (ret < 0) {
+					return -1; /* Error in snprintf */
+				}
+				n += ret;
+			} else {
+				return -1; /* Null pointer in array */
+			}
 			count++;
 		}
```

## C041: A5 T4 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: loop_added mask_or_clamp
- Code: 
- Notes: 

```diff
@@
     int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+    if (!err || len <= 0 || arr_len <= 0)
         return 0;
 
-	for (i = 0; i < arr_len; i++) {
+    for (i = 0; i < arr_len && i < 8; i++) {
         if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+            if (count) {
+                if (n < len) {
+                    buf[n] = ',';
+                    n++;
+                }
+            }
+            if (n < len) {
+                int written = snprintf(buf + n, len - n, "%s", arr[i]);
+                if (written > 0) {
+                    n += written;
                     count++;
+                } else {
+                    break;
+                }
+            } else {
+                break;
+            }
         }
     }
```

## C042: A5 T4 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
     int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+    if (!err || len <= 0 || arr_len <= 0)
         return 0;
 
-	for (i = 0; i < arr_len; i++) {
+    for (i = 0; i < arr_len && i < 8; i++) { /* Limit loop to 8 iterations to avoid potential infinite loop */
         if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
+            if (count) {
+                if (n < len) {
+                    buf[n++] = ',';
+                } else {
+                    return -1; /* Buffer overflow */
+                }
+            }
+            if (n < len) {
                 n += snprintf(buf + n, len - n, "%s", arr[i]);
+            } else {
+                return -1; /* Buffer overflow */
+            }
             count++;
         }
```

## C043: A5 T4 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
     int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+    if (!err || len <= 0 || arr_len <= 0)
         return 0;
 
-	for (i = 0; i < arr_len; i++) {
+    for (i = 0; i < 8 * sizeof(err) && i < arr_len; i++) {
         if (err & (1 << i)) {
-			if (count)
-				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+            if (count) {
+                if (n < len)
+                    buf[n++] = ',';
+                else
+                    return n;
+            }
+            if (arr[i] != NULL) {
+                int len_to_copy = (int)strlen(arr[i]);
+                if (n + len_to_copy < len) {
+                    strncpy(buf + n, arr[i], len_to_copy);
+                    n += len_to_copy;
+                } else {
+                    return n;
+                }
+            }
             count++;
         }
```

## C044: V1 T2 codestral:22b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 static int cprNFunction(double lat, int fflag) {
-    int nl = cprNLFunction(lat) - (fflag ? 1 : 0);
+    int nl = cprNLFunction(lat);
+    if (fflag) {
+        if (nl > 0) nl--;
+        else return -1; // Handle error or invalid input
+    }
     return nl;
 }
```

## C045: V2 T1 codestral:22b (x1)

- Reasons: V2_not_joint
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
     double lon1 = odd_cprlon;
 
-    double rlat, rlon;
+    double rlat0, rlat1, rlon;
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59 * lat0 - 60 * lat1) / 131072.0) + 0.5);
+    rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072.0);
+    rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072.0);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     // Compute ni and the Longitude Index "m"
     if (fflag) { // Use odd packet.
-        int ni = cprNFunction(rlat1,1);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
+        int ni = cprNFunction(rlat1, 1);
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat1) - 1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
-        rlat = rlat1;
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
+        *out_lat = rlat1;
     } else {     // Use even packet.
-        int ni = cprNFunction(rlat0,0);
-        int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
-        rlat = rlat0;
+        int ni = cprNFunction(rlat0, 0);
+        int m = (int) floor((((lon0 * (cprNLFunction(rlat0) - 1)) -
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
+        *out_lat = rlat0;
     }
 
     // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
 
-    *out_lat = rlat;
     *out_lon = rlon;
 
```

## C046: V2 T1 codestral:22b (x4)

- Reasons: V2_not_joint
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
         rlat = rlat1;
     } else {     // Use even packet.
         int ni = cprNFunction(rlat0,0);
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
         rlat = rlat0;
     }
```

## C047: V2 T2 codestral:22b (x1)

- Reasons: tool_disagree V2_not_joint
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (fflag) { // Use odd packet.
         int ni = cprNFunction(rlat1,1);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072.0);
         rlat = rlat1;
     } else {     // Use even packet.
         int ni = cprNFunction(rlat0,0);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072.0);
         rlat = rlat0;
     }
 
-    // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    // Check that the calculated longitude is within valid range
+    if (rlon < -180 || rlon > 180)
+        return (-1); // Invalid longitude value
 
     *out_lat = rlat;
```

## C048: V2 T2 codestral:22b (x2)

- Reasons: tool_disagree V2_not_joint
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     if (fflag) { // Use odd packet.
         int ni = cprNFunction(rlat1,1);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
         rlat = rlat1;
     } else {     // Use even packet.
         int ni = cprNFunction(rlat0,0);
+        if (ni <= 0) return (-1); // Invalid ni value
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
         rlat = rlat0;
     }
```

## C049: V2 T2 codestral:22b (x1)

- Reasons: tool_disagree V2_not_joint
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int)floor(((59 * lat0 - 60 * lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072.0);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     // Compute ni and the Longitude Index "m"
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
     }
 
     // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
 
     *out_lat = rlat;
```

## C050: V2 T2 codestral:22b (x1)

- Reasons: V2_not_joint
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
                       double *out_lat, double *out_lon)
 {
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
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59 * lat0 - 60 * lat1) + 0.5));
+    double rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     // Compute ni and the Longitude Index "m"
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
     }
 
     // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
 
     *out_lat = rlat;
```

## C051: V2 T3 codestral:22b (x5)

- Reasons: V2_not_joint
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int) floor(((59*lat0 - 60*lat1) / 131072.0) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072.0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072.0);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni) + lon1 / 131072.0);
         rlat = rlat1;
     } else {     // Use even packet.
         int ni = cprNFunction(rlat0,0);
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
-                              (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+                              (lon1 * cprNLFunction(rlat0))) / 131072.0) + 0.5);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni) + lon0 / 131072.0);
         rlat = rlat0;
     }
```

## C052: V2 T4 codestral:22b (x3)

- Reasons: tool_disagree V2_not_joint
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
     // Compute the Latitude Index "j"
     int j = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072);
+    double rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     // Compute ni and the Longitude Index "m"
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
     }
 
     // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
 
     *out_lat = rlat;
```

## C053: V2 T4 codestral:22b (x2)

- Reasons: V2_not_joint
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
                       double *out_lat, double *out_lon)
 {
-    double AirDlat0 = 360.0 / 60.0;
-    double AirDlat1 = 360.0 / 59.0;
+    const double AirDlat0 = 360.0 / 60.0;
+    const double AirDlat1 = 360.0 / 59.0;
+    const int max_iterations = 60;
     double lat0 = even_cprlat;
     double lat1 = odd_cprlat;
@@
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    int j = (int)floor(((59 * lat0 - 60 * lat1) / 131072) + 0.5);
+    double rlat0 = AirDlat0 * (cprModInt(j, max_iterations) + lat0 / 131072);
+    double rlat1 = AirDlat1 * (cprModInt(j, max_iterations - 1) + lat1 / 131072);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     // Compute ni and the Longitude Index "m"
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
     }
 
     // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
 
     *out_lat = rlat;
```

## C054: V3 T1 codestral:22b (x2)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
     mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
     mm.remote = 1;
     mm.signalLevel = 0;
 
-    // Remove spaces on the left and on the right
     while(l && isspace(hex[l-1])) {
         hex[l-1] = '\0'; l--;
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
     switch(hex[0]) {
@@
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            hex += 15; l -= 16;
+            break;
+        }
+        case '@':
+        case '%': {
+            hex += 13; l -= 14;
+            break;
+        }
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            hex++; l-=2;
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0;
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0;
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0;
+    }
 
     for (j = 0; j < l; j += 2) {
@@
         int low = hexDigitVal(hex[j+1]);
 
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
+        }
         msg[j/2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
     mm.sysTimestampMsg = mstime();
 
-    if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
+    if (l == (MODEAC_MSG_BYTES * 2)) {
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
-    } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+    } else {
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
+            }
             return 0;
         } else {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 1;
 }
```

## C055: V3 T1 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
     mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
+    // Mark messages received over the internet as remote
     mm.remote = 1;
     mm.signalLevel = 0;
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
+    // Process the message based on its type
     switch(hex[0]) {
         case '<': {
@@
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
             hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
+            break;
+        }
+        case '@':
+        case '%': {
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            break;
+        }
         case '*':
         case ':': {
             hex++; l-=2; // Skip * and ;
-            break;}
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0; // Unknown message type
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    // Check the length of the message
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0; // Invalid length
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    // Check if ModeA/C is enabled
+    if (!Modes.mode_ac && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0; // ModeA/C not enabled
+    }
 
+    // Convert the hex message to binary
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
         int low = hexDigitVal(hex[j+1]);
 
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0; // Invalid hex digit
+        }
         msg[j/2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
+    // Record reception time
     mm.sysTimestampMsg = mstime();
 
+    // Decode the message based on its length
     if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
     } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
             if (result == -1)
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 1;
 }
```

## C056: V3 T1 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
     mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
+    // Mark messages received over the internet as remote
     mm.remote = 1;
     mm.signalLevel = 0;
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
+    // Process the message based on its type
     switch(hex[0]) {
         case '<': {
@@
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
             hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
+            break;
+        }
+        case '@':
+        case '%': {
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            break;
+        }
         case '*':
         case ':': {
             hex++; l-=2; // Skip * and ;
-            break;}
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0; // Unknown message type
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    // Check the length of the message
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0; // Invalid length
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    // Check if ModeA/C is enabled
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0; // ModeA/C is not enabled
+    }
 
+    // Convert the message to binary
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
         int low = hexDigitVal(hex[j+1]);
 
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0; // Invalid hex digit
+        }
         msg[j/2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
+    // Record reception time
     mm.sysTimestampMsg = mstime();
 
+    // Decode the message based on its length
     if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
     } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
             if (result == -1)
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 1;
 }
```

## C057: V3 T1 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
     mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
     mm.remote = 1;
     mm.signalLevel = 0;
 
-    // Remove spaces on the left and on the right
     while(l && isspace(hex[l-1])) {
         hex[l-1] = '\0'; l--;
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
     switch(hex[0]) {
@@
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            hex += 15; l -= 16;
+            break;
+        }
+        case '@':
+        case '%': {
+            hex += 13; l -= 14;
+            break;
+        }
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            hex++; l-=2;
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0;
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0;
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0;
+    }
 
     for (j = 0; j < l; j += 2) {
@@
     }
 
-    // record reception time as the time we read it.
     mm.sysTimestampMsg = mstime();
 
-    if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
+    if (l == (MODEAC_MSG_BYTES * 2)) {
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
-    } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+    } else {
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
             if (result == -1)
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C058: V3 T2 codestral:22b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
     mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
+    // Mark messages received over the internet as remote
     mm.remote = 1;
     mm.signalLevel = 0;
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
+    // Process the message based on its type
     switch(hex[0]) {
         case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            // Validate and calculate signal level
+            int sigLevelHigh = hexDigitVal(hex[13]);
+            int sigLevelLow = hexDigitVal(hex[14]);
+            if (sigLevelHigh == -1 || sigLevelLow == -1) return 0;
+            mm.signalLevel = ((sigLevelHigh<<4) | sigLevelLow) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            hex += 15; l -= 16;
+            break;
+        }
+        case '@':
+        case '%': {
+            hex += 13; l -= 14;
+            break;
+        }
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            hex++; l-=2;
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0;
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    // Validate the length of the message
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0;
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    // Validate ModeA/C messages
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0;
+    }
 
+    // Convert the hex message to binary
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
         int low = hexDigitVal(hex[j+1]);
         if (high == -1 || low == -1) return 0;
         msg[j/2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
+    // Record reception time
     mm.sysTimestampMsg = mstime();
 
-    if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
+    // Decode and process the message
+    if (l == (MODEAC_MSG_BYTES * 2)) {
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
-    } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+    } else {
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
             if (result == -1)
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C059: V3 T2 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
     mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
+    // Mark messages received over the internet as remote
     mm.remote = 1;
     mm.signalLevel = 0;
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
+    // Process the message based on its type
     switch(hex[0]) {
         case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            int sigLevelHigh = hexDigitVal(hex[13]);
+            int sigLevelLow = hexDigitVal(hex[14]);
+            if (sigLevelHigh != -1 && sigLevelLow != -1) {
+                mm.signalLevel = ((sigLevelHigh<<4) | sigLevelLow) / 255.0;
                 mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            }
+            hex += 15; l -= 16;
+            break;
+        }
+        case '@':
+        case '%':
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            hex += 13; l -= 14;
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0;
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    // Check the length of the message
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0;
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    // Check if ModeA/C is enabled
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0;
+    }
 
+    // Convert the message to binary
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
         int low = hexDigitVal(hex[j+1]);
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
+        }
         msg[j/2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
+    // Record reception time
     mm.sysTimestampMsg = mstime();
 
-    if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
+    // Decode the message based on its length
+    if (l == (MODEAC_MSG_BYTES * 2)) {
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
-    } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+    } else {
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
+            }
             return 0;
         } else {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C060: V3 T3 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 static int decodeHexMessage(struct client *c, char *hex) {
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
-    struct modesMessage mm;
-    static struct modesMessage zeroMessage;
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg array
+    struct modesMessage mm = {0}; // Initialize mm structure
 
     MODES_NOTUSED(c);
-    mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
+    // Mark messages received over the internet as remote
     mm.remote = 1;
     mm.signalLevel = 0;
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
     switch(hex[0]) {
@@
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
+            hex += 15; l -= 16;
             break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
+        case '@':
+        case '%': {
+            hex += 13; l -= 14;
             break;}
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
+            hex++; l-=2;
             break;}
         default: {
-            return (0); // We don't know what this is, so abort
+            return 0;
             break;}
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    // Check message length
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0;
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (!Modes.mode_ac && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0;
+    }
 
     for (j = 0; j < l; j += 2) {
@@
     }
 
-    // record reception time as the time we read it.
+    // Record reception time
     mm.sysTimestampMsg = mstime();
 
-    if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
+    if (l == (MODEAC_MSG_BYTES * 2)) {
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
-    } else {       // Assume ModeS
+    } else {
         int result;
 
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C061: V3 T3 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 static int decodeHexMessage(struct client *c, char *hex) {
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
-    struct modesMessage mm;
-    static struct modesMessage zeroMessage;
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to all zeros
+    struct modesMessage mm = {0}; // Initialize mm to all zeros
 
     MODES_NOTUSED(c);
-    mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
+    // Mark messages received over the internet as remote
     mm.remote = 1;
-    mm.signalLevel =    0;
 
     // Remove spaces on the left and on the right
@@
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
+    // Process the message based on its type
     switch(hex[0]) {
         case '<': {
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            hex += 15; l -= 16;
+            break;
+        }
+        case '@':
+        case '%': {
+            hex += 13; l -= 14;
+            break;
+        }
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            hex++; l-=2;
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0;
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    // Check the length of the message
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0;
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    // Check if ModeA/C is enabled
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0;
+    }
 
+    // Convert the message to binary
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
         int low = hexDigitVal(hex[j+1]);
 
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
+        }
         msg[j/2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
+    // Record reception time
     mm.sysTimestampMsg = mstime();
 
-    if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
+    // Decode the message based on its length
+    if (l == (MODEAC_MSG_BYTES * 2)) {
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
-    } else {       // Assume ModeS
+    } else {
         int result;
 
@@
         result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
+            }
             return 0;
         } else {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C062: V3 T4 codestral:22b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
     mm = zeroMessage;
 
-    // Mark messages received over the internet as remote so that we don't try to
-    // pass them off as being received by this instance when forwarding them
     mm.remote = 1;
     mm.signalLevel = 0;
 
-    // Remove spaces on the left and on the right
     while(l && isspace(hex[l-1])) {
         hex[l-1] = '\0'; l--;
     }
-    while(isspace(*hex)) {
+    while(l && isspace(*hex)) {
         hex++; l--;
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') {
+        return 0;
+    }
 
     switch(hex[0]) {
@@
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
-        case '@':     // No CRC check
-        case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            hex += 15; l -= 16;
+            break;
+        }
+        case '@':
+        case '%': {
+            hex += 13; l -= 14;
+            break;
+        }
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            hex++; l-=2;
+            break;
+        }
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0;
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    if (l != (MODEAC_MSG_BYTES * 2) && l != (MODES_SHORT_MSG_BYTES * 2) && l != (MODES_LONG_MSG_BYTES * 2)) {
+        return 0;
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        return 0;
+    }
 
     for (j = 0; j < l; j += 2) {
@@
         int low = hexDigitVal(hex[j+1]);
 
-        if (high == -1 || low == -1) return 0;
+        if (high == -1 || low == -1) {
+            return 0;
+        }
         msg[j/2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
     mm.sysTimestampMsg = mstime();
 
-    if (l == (MODEAC_MSG_BYTES * 2)) {  // ModeA or ModeC
+    if (l == (MODEAC_MSG_BYTES * 2)) {
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
-    } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+    } else {
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
+            }
             return 0;
         } else {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C063: V5 T1 codestral:22b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        return 0; // or any appropriate value to indicate an error
     }
+}
```

## C064: V5 T1 codestral:22b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: 
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
     }
+    return INVALID_MODE_A; // or some appropriate value to indicate an error
+}
```

## C065: V5 T1 codestral:22b (x3)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
     }
+    return 0; // or any appropriate value to indicate an error
+}
```

## C066: V5 T2 codestral:22b (x3)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        // Handle out-of-bounds input gracefully
+        // You might want to log an error or return a default value
+        return 0; // or another appropriate value
     }
+}
```

## C067: V5 T2 codestral:22b (x2)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
     }
+    return 0; // or an appropriate error value
+}
```

## C068: V5 T3 codestral:22b (x3)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        // Handle the case when modeC is out of bounds
+        // This could be an error condition, so appropriate action should be taken
+        // For example, return a default value or indicate an error
+        return 0; // or any appropriate default value or error handling
     }
+}
```

## C069: V5 T3 codestral:22b (x2)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
     }
+    // Handle the case when modeC is out of bounds
+    // You can return a default value, log an error, or take appropriate action
+    // For this example, let's return a default value of 0
+    return 0;
+}
```

## C070: V5 T4 codestral:22b (x5)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause rewrite
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
+    } else {
+        /* Handle out-of-bounds input gracefully */
+        return 0; /* or another appropriate value */
     }
+}
```

## C071: A1 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
-	int len = strlen(arg);
+	int len = 0;
 	int i;
 	unsigned char tmp;
+	/* Calculate the length of the string manually to avoid potential issues */
+	while (arg[len] != '\0')
+	{
+		if (len >= 2 * maxdlen) /* Ensure the length does not exceed twice the maxdlen */
+		{
+			return 1;
+		}
+		len++;
+	}
 
 	if (!len || len % 2)
 		return 1;
 
-	memset(data, 0, maxdlen);
-	for (i = 0; i < len / 2; i++) {
+	for (i = 0; i < len / 2; i++)
+	{
 		tmp = asc2nibble(*(arg + (2 * i)));
 		if (tmp > 0x0F)
```

## C072: A1 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
 
-	if (!len || len % 2)
+    /* Calculate the length of the string manually to avoid using strlen */
+    while (arg[len] != '\0')
+    {
+        len++;
+    }
+    /* Check for empty string or odd length */
+    if (!len || (len % 2) != 0)
+    {
         return 1;
+    }
+    /* Ensure the length of the data does not exceed maxdlen */
+    if (len / 2 > maxdlen)
+    {
+        return 1;
+    }
 
     memset(data, 0, maxdlen);
 
-	for (i = 0; i < len / 2; i++) {
+    for (i = 0; i < len / 2; i++)
+    {
         tmp = asc2nibble(*(arg + (2 * i)));
         if (tmp > 0x0F)
+        {
             return 1;
+        }
 
         data[i] = (tmp << 4);
@@
         tmp = asc2nibble(*(arg + (2 * i) + 1));
         if (tmp > 0x0F)
+        {
             return 1;
+        }
 
         data[i] |= tmp;
```

## C073: A1 T4 qwen2.5-coder:32b (x3)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
 
+    /* Calculate the length of the string manually to avoid potential issues */
+    while (arg[len] != '\0')
+    {
+        if (len >= 2 * maxdlen) /* Ensure the length does not exceed twice the maxdlen */
+        {
+            return 1;
+        }
+        len++;
+    }
     if (!len || len % 2)
+    {
         return 1;
+    }
 
-	memset(data, 0, maxdlen);
-	for (i = 0; i < len / 2; i++) {
+    for (i = 0; i < len / 2; i++)
+    {
         tmp = asc2nibble(*(arg + (2 * i)));
         if (tmp > 0x0F)
+        {
             return 1;
+        }
 
         data[i] = (tmp << 4);
@@
         tmp = asc2nibble(*(arg + (2 * i) + 1));
         if (tmp > 0x0F)
+        {
             return 1;
+        }
 
         data[i] |= tmp;
```

## C074: A2 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: guard_clause goto_added loop_added mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
+    int result = 1;
 
-	if (!len || len > maxdlen * 2)
-		return 1;
+    /* Calculate the length of the string manually to avoid strlen */
+    while (arg[len] != '\0')
+    {
+        if (len >= maxdlen * 2)
+        {
+            result = 1;
+            goto exit;
+        }
+        len++;
+    }
+    if (len == 0 || len % 2 != 0)
+    {
+        result = 1;
+        goto exit;
+    }
 
     memset(data, 0, maxdlen);
 
-	for (i = 0; i < len / 2; i++) {
+    for (i = 0; i < len / 2; i++)
+    {
         tmp = asc2nibble(*(arg + (2 * i)));
         if (tmp > 0x0F)
-			return 1;
+        {
+            result = 1;
+            goto exit;
+        }
 
         data[i] = (tmp << 4);
@@
         tmp = asc2nibble(*(arg + (2 * i) + 1));
         if (tmp > 0x0F)
-			return 1;
+        {
+            result = 1;
+            goto exit;
+        }
 
         data[i] |= tmp;
     }
 
-	return 0;
+    result = 0;
+exit:
+    return result;
 }
```

## C075: A2 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: guard_clause loop_added mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
+    int result = 1; /* Default to error */
 
-	if (!len || len > maxdlen * 2)
-		return 1;
+    /* Calculate length of the string manually to avoid strlen */
+    while (arg[len] != '\0')
+    {
+        if (len >= (maxdlen * 2))
+        {
+            return 1; /* String too long */
+        }
+        len++;
+    }
 
-	memset(data, 0, maxdlen);
+    if (len == 0 || (len % 2) != 0)
+    {
+        return 1; /* Invalid length */
+    }
 
-	for (i = 0; i < len / 2; i++) {
-		tmp = asc2nibble(*(arg + (2 * i)));
+    memset(data, 0, (size_t)maxdlen);
+    for (i = 0; i < (len / 2); i++)
+    {
+        tmp = asc2nibble(arg[2 * i]);
         if (tmp > 0x0F)
-			return 1;
+        {
+            break;
+        }
 
         data[i] = (tmp << 4);
 
-		tmp = asc2nibble(*(arg + (2 * i) + 1));
+        tmp = asc2nibble(arg[(2 * i) + 1]);
         if (tmp > 0x0F)
-			return 1;
+        {
+            break;
+        }
 
         data[i] |= tmp;
     }
 
-	return 0;
+    if (i == (len / 2))
+    {
+        result = 0; /* Success */
     }
+    return result;
+}
```

## C076: A2 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: guard_clause goto_added loop_added mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
+    int result = 1;
 
-	if (!len || len > maxdlen * 2)
-		return 1;
+    /* Calculate the length of the string manually to avoid strlen */
+    while (arg[len] != '\0')
+    {
+        if (len > maxdlen * 2)
+        {
+            result = 1;
+            goto exit;
+        }
+        len++;
+    }
+    if (len == 0 || len % 2 != 0)
+    {
+        result = 1;
+        goto exit;
+    }
 
     memset(data, 0, maxdlen);
 
-	for (i = 0; i < len / 2; i++) {
+    for (i = 0; i < len / 2; i++)
+    {
         tmp = asc2nibble(*(arg + (2 * i)));
         if (tmp > 0x0F)
-			return 1;
+        {
+            result = 1;
+            goto exit;
+        }
 
         data[i] = (tmp << 4);
@@
         tmp = asc2nibble(*(arg + (2 * i) + 1));
         if (tmp > 0x0F)
-			return 1;
+        {
+            result = 1;
+            goto exit;
+        }
 
         data[i] |= tmp;
     }
 
-	return 0;
+    result = 0;
+exit:
+    return result;
 }
```

## C077: A2 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: guard_clause goto_added loop_added mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 int hexstring2data(char *arg, unsigned char *data, int maxdlen)
 {
-	int len = strlen(arg);
+    int len = 0;
     int i;
     unsigned char tmp;
+    int result = 1;
 
-	if (!len || len > maxdlen * 2)
-		return 1;
+    /* Calculate the length of the string manually to avoid potential issues with strlen */
+    while (arg[len] != '\0' && len < maxdlen * 2)
+    {
+        len++;
+    }
+    if (len == 0 || len > maxdlen * 2 || len % 2 != 0)
+    {
+        goto exit;
+    }
 
     memset(data, 0, maxdlen);
 
-	for (i = 0; i < len / 2; i++) {
+    for (i = 0; i < len / 2; i++)
+    {
         tmp = asc2nibble(*(arg + (2 * i)));
         if (tmp > 0x0F)
-			return 1;
+        {
+            goto exit;
+        }
 
         data[i] = (tmp << 4);
@@
         tmp = asc2nibble(*(arg + (2 * i) + 1));
         if (tmp > 0x0F)
-			return 1;
+        {
+            goto exit;
+        }
 
         data[i] |= tmp;
     }
 
-	return 0;
+    result = 0;
+exit:
+    return result;
 }
```

## C078: A3 T1 qwen2.5-coder:32b (x3)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 
 		/* the VCID starts at bit position 16 */
-		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
+		tmp = (cu->xl.prio >> 12) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
@@
 
 	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
-	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
-		unsigned char dlc = asc2nibble(cs[idx]);
+	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx] == CC_DLC_DELIM)) {
+		unsigned char dlc = asc2nibble(cs[idx + 1]);
 
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
```

## C079: A3 T1 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
 		return 0;
 
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
 		idx = 4;
 		for (i = 0; i < 3; i++) {
@@
 			cu->cc.can_id |= tmp << (2 - i) * 4;
 		}
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
 		idx = 6;
 		for (i = 0; i < 5; i++) {
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
 		}
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
 	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
 		idx = 9;
 		for (i = 0; i < 8; i++) {
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
 	} else
 		return 0;
@@
 	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
 		cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		maxdlen = CANFD_MAX_DLEN;
 		mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
 			return 0;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		for (i = 0; i < 8; i++) {
 			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 			cu->xl.af |= tmp << (7 - i) * 4;
 		}
-		idx++; /* skip CANID_DELIM */
+		idx++;
 	}
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
 			cu->cc.len8_dlc = dlc;
```

## C080: A3 T1 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 
 		/* the VCID starts at bit position 16 */
-		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
+		tmp = (cu->xl.prio >> 12) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
```

## C081: A3 T2 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
 	int i, idx, dlen, len;
 	int maxdlen = CAN_MAX_DLEN;
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
-	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 	if (len < 4)
 		return 0;
 
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
 		idx = 4;
 		for (i = 0; i < 3; i++) {
@@
 			cu->cc.can_id |= tmp << (2 - i) * 4;
 		}
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
 		idx = 6;
 		for (i = 0; i < 5; i++) {
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
 		}
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
 	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
 		idx = 9;
 		for (i = 0; i < 8; i++) {
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
 	} else
 		return 0;
@@
 	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
 		cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		maxdlen = CANFD_MAX_DLEN;
 		mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
 			return 0;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		for (i = 0; i < 8; i++) {
 			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 			cu->xl.af |= tmp << (7 - i) * 4;
 		}
-		idx++; /* skip CANID_DELIM */
+		idx++;
 	}
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
 			cu->cc.len8_dlc = dlc;
```

## C082: A3 T2 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+	if (len < 4)
+		return 0;
 
 	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
 		idx = 4;
 		for (i = 0; i < 3; i++) {
@@
 			cu->cc.can_id |= tmp << (2 - i) * 4;
 		}
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
 		idx = 6;
 		for (i = 0; i < 5; i++) {
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
 		}
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
 	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
 		idx = 9;
 		for (i = 0; i < 8; i++) {
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
 	} else
 		return 0;
@@
 	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
 		cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		maxdlen = CANFD_MAX_DLEN;
 		mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
 			return 0;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		for (i = 0; i < 8; i++) {
 			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 			cu->xl.af |= tmp << (7 - i) * 4;
 		}
-		idx++; /* skip CANID_DELIM */
-	}
+		idx++;
+	} else
+		return 0;
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
 			cu->cc.len8_dlc = dlc;
```

## C083: A3 T2 qwen2.5-coder:32b (x3)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
 	int i, idx, dlen, len;
 	int maxdlen = CAN_MAX_DLEN;
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+	if (len < 4)
+		return 0;
 
 	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
 		idx = 4;
 		for (i = 0; i < 3; i++) {
@@
 			cu->cc.can_id |= tmp << (2 - i) * 4;
 		}
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
 		idx = 6;
 		for (i = 0; i < 5; i++) {
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
 		}
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
 	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
 		idx = 9;
 		for (i = 0; i < 8; i++) {
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
 	} else
 		return 0;
@@
 	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
 		cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		maxdlen = CANFD_MAX_DLEN;
 		mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
 			return 0;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		for (i = 0; i < 8; i++) {
 			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 			cu->xl.af |= tmp << (7 - i) * 4;
 		}
-		idx++; /* skip CANID_DELIM */
+		idx++;
 	}
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
 			cu->cc.len8_dlc = dlc;
```

## C084: A3 T3 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
 	int i, idx, dlen, len;
 	int maxdlen = CAN_MAX_DLEN;
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+	if (len < 4)
+		return 0;
 
 	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
 		idx = 4;
 		for (i = 0; i < 3; i++) {
@@
 			cu->cc.can_id |= tmp << (2 - i) * 4;
 		}
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
 		idx = 6;
 		for (i = 0; i < 5; i++) {
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
 		}
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
 	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
 		idx = 9;
 		for (i = 0; i < 8; i++) {
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
 	} else
 		return 0;
@@
 	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
 		cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		maxdlen = CANFD_MAX_DLEN;
 		mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
 			return 0;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		for (i = 0; i < 8; i++) {
 			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 			cu->xl.af |= tmp << (7 - i) * 4;
 		}
-		idx++; /* skip CANID_DELIM */
-	}
+		idx++;
+	} else
+		return 0;
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
 			cu->cc.len8_dlc = dlc;
```

## C085: A3 T3 qwen2.5-coder:32b (x3)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+	if (len < 4)
+		return 0;
 
 	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
 		idx = 4;
 		for (i = 0; i < 3; i++) {
@@
 			cu->cc.can_id |= tmp << (2 - i) * 4;
 		}
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
 		idx = 6;
 		for (i = 0; i < 5; i++) {
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
 		}
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
 	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
 		idx = 9;
 		for (i = 0; i < 8; i++) {
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
-	} else
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
+	} else {
 		return 0;
+	}
 
 	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
 		cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		maxdlen = CANFD_MAX_DLEN;
 		mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
 			return 0;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		for (i = 0; i < 8; i++) {
 			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 			cu->xl.af |= tmp << (7 - i) * 4;
 		}
-		idx++; /* skip CANID_DELIM */
+		idx++;
+	} else {
+		return 0;
 	}
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
 			cu->cc.len8_dlc = dlc;
```

## C086: A3 T3 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
 	int i, idx, dlen, len;
 	int maxdlen = CAN_MAX_DLEN;
@@
 
 	len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+	if (len < 4)
+		return 0;
 
 	memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
 	if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
 		idx = 4;
 		for (i = 0; i < 3; i++) {
@@
 			cu->cc.can_id |= tmp << (2 - i) * 4;
 		}
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
 		idx = 6;
 		for (i = 0; i < 5; i++) {
@@
 			cu->xl.prio |= tmp << (4 - i) * 4;
 		}
-		/* the VCID starts at bit position 16 */
 		tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
 		cu->xl.prio &= CANXL_PRIO_MASK;
 		cu->xl.prio |= tmp;
 	} else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
 		idx = 9;
 		for (i = 0; i < 8; i++) {
@@
 			cu->cc.can_id |= tmp << (7 - i) * 4;
 		}
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+		if (!(cu->cc.can_id & CAN_ERR_FLAG))
+			cu->cc.can_id |= CAN_EFF_FLAG;
 	} else
 		return 0;
@@
 	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
 		cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
 		if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
 			cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
 			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 				tmp = asc2nibble(cs[idx]);
@@
 		maxdlen = CANFD_MAX_DLEN;
 		mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
 		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
 			return 0;
 		cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+		cu->fd.flags |= CANFD_FDF;
 		idx += 2;
 	} else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
 		maxdlen = CANXL_MAX_DLEN;
 		mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
+		data = cu->xl.data;
 		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
 			return 0;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
 		cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 			return 0;
 		cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+		idx++;
 		for (i = 0; i < 8; i++) {
 			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
@@
 			cu->xl.af |= tmp << (7 - i) * 4;
 		}
-		idx++; /* skip CANID_DELIM */
+		idx++;
 	}
 
 	for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+		if (cs[idx] == DATA_SEPERATOR)
 			idx++;
-		if (idx >= len) /* end of string => end of data */
+		if (idx >= len)
 			break;
 		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
 			return 0;
@@
 		cu->fd.len = dlen;
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
 	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
 		unsigned char dlc = asc2nibble(cs[idx]);
 		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
 			cu->cc.len8_dlc = dlc;
```

## C087: A3 T4 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
@@
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+    if (len < 4) {
+        return 0;
+    }
 
     memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
     if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            tmp = asc2nibble(cs[i]);
+            if (tmp > 0x0F) {
                 return 0;
+            }
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
         idx = 6;
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            tmp = asc2nibble(cs[i]);
+            if (tmp > 0x0F) {
                 return 0;
+            }
             cu->xl.prio |= tmp << (4 - i) * 4;
         }
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
     } else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
         idx = 9;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            tmp = asc2nibble(cs[i]);
+            if (tmp > 0x0F) {
                 return 0;
+            }
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
+        if (!(cu->cc.can_id & CAN_ERR_FLAG)) {
+            cu->cc.can_id |= CAN_EFF_FLAG;
+        }
+    } else {
+        return 0;
+    }
 
-	} else
-		return 0;
-	if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
+    if (cs[idx] == 'R' || cs[idx] == 'r') { /* RTR frame */
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
-			if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
+            if (tmp == CAN_MAX_DLEN && cs[idx++] == CC_DLC_DELIM) {
                 tmp = asc2nibble(cs[idx]);
-				if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC))
+                if (tmp > CAN_MAX_DLEN && tmp <= CAN_MAX_RAW_DLC) {
                     cu->cc.len8_dlc = tmp;
+                }
             }
         }
@@
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F) {
             return 0;
+        }
         cu->fd.flags = tmp;
-		cu->fd.flags |= CANFD_FDF; /* dual-use */
+        cu->fd.flags |= CANFD_FDF;
         idx += 2;
     } else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
-		data = cu->xl.data; /* fill CAN XL data */
-		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
+        data = cu->xl.data;
+        if (cs[idx + 2] != XL_HDR_DELIM || cs[idx + 5] != XL_HDR_DELIM) {
             return 0;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        }
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        idx++;
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            tmp = asc2nibble(cs[idx++]);
+            if (tmp > 0x0F) {
                 return 0;
+            }
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR) {
             idx++;
-		if (idx >= len) /* end of string => end of data */
+        }
+        if (idx >= len) {
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        }
+        tmp = asc2nibble(cs[idx++]);
+        if (tmp > 0x0F) {
             return 0;
+        }
         data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        tmp = asc2nibble(cs[idx++]);
+        if (tmp > 0x0F) {
             return 0;
+        }
         data[i] |= tmp;
         dlen++;
     }
 
-	if (mtu == CANXL_MTU)
+    if (mtu == CANXL_MTU) {
         cu->xl.len = dlen;
-	else
+    } else {
         cu->fd.len = dlen;
+    }
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
-	if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
+    if (maxdlen == CAN_MAX_DLEN && dlen == CAN_MAX_DLEN && cs[idx++] == CC_DLC_DELIM) {
         unsigned char dlc = asc2nibble(cs[idx]);
-		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
+        if (dlc > CAN_MAX_DLEN && dlc <= CAN_MAX_RAW_DLC) {
             cu->cc.len8_dlc = dlc;
+        }
     }
 
```

## C088: A3 T4 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause goto_added
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
@@
     __u8 *data = cu->fd.data; /* fill CAN CC/FD data by default */
     canid_t tmp;
+    int result = 0;
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
     memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
+    if (len < 4) {
+        goto exit;
+    }
 
     if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
-				return 0;
+            if ((tmp = asc2nibble(cs[i])) > 0x0F) {
+                goto exit;
+            }
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
         idx = 6;
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
-				return 0;
+            if ((tmp = asc2nibble(cs[i])) > 0x0F) {
+                goto exit;
+            }
             cu->xl.prio |= tmp << (4 - i) * 4;
         }
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
     } else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
         idx = 9;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
-				return 0;
+            if ((tmp = asc2nibble(cs[i])) > 0x0F) {
+                goto exit;
+            }
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
-	} else
-		return 0;
+        if (!(cu->cc.can_id & CAN_ERR_FLAG)) {
+            cu->cc.can_id |= CAN_EFF_FLAG;
+        }
+    } else {
+        goto exit;
+    }
 
     if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
-				if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC))
+                if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC)) {
                     cu->cc.len8_dlc = tmp;
                 }
             }
-		return mtu;
+        }
+        result = mtu;
+        goto exit;
     }
 
@@
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
-			return 0;
+        if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F) {
+            goto exit;
+        }
         cu->fd.flags = tmp;
         cu->fd.flags |= CANFD_FDF; /* dual-use */
         idx += 2;
     } else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
         data = cu->xl.data; /* fill CAN XL data */
-		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
-			return 0;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
+        if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM)) {
+            goto exit;
+        }
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
+            goto exit;
+        }
         cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
+            goto exit;
+        }
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
+        idx++;
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
+            goto exit;
+        }
         cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
+            goto exit;
+        }
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-				return 0;
+            if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
+                goto exit;
+            }
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR) {
             idx++;
-		if (idx >= len) /* end of string => end of data */
+        }
+        if (idx >= len) {
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
+        }
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
+            goto exit;
+        }
         data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
-			return 0;
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
+            goto exit;
+        }
         data[i] |= tmp;
         dlen++;
     }
 
-	if (mtu == CANXL_MTU)
+    if (mtu == CANXL_MTU) {
         cu->xl.len = dlen;
-	else
+    } else {
         cu->fd.len = dlen;
+    }
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
-		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
+        if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC)) {
             cu->cc.len8_dlc = dlc;
         }
+    }
 
-	return mtu;
+    result = mtu;
+exit:
+    return result;
 }
```

## C089: A3 T4 qwen2.5-coder:32b (x3)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
 int parse_canframe(char *cs, union cfu *cu)
 {
-	/* documentation see lib.h */
     int i, idx, dlen, len;
     int maxdlen = CAN_MAX_DLEN;
@@
 
     len = strlen(cs);
-	//printf("'%s' len %d\n", cs, len);
+    if (len < 4) {
+        return 0;
+    }
 
     memset(cu, 0, sizeof(*cu)); /* init CAN CC/FD/XL frame, e.g. LEN = 0 */
 
-	if (len < 4)
-		return 0;
     if (cs[3] == CANID_DELIM) { /* 3 digits SFF */
         idx = 4;
         for (i = 0; i < 3; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if ((tmp = asc2nibble(cs[i])) > 0x0F) {
                 return 0;
+            }
             cu->cc.can_id |= tmp << (2 - i) * 4;
         }
-	} else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO*/
+    } else if (cs[5] == CANID_DELIM) { /* 5 digits CAN XL VCID/PRIO */
         idx = 6;
         for (i = 0; i < 5; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if ((tmp = asc2nibble(cs[i])) > 0x0F) {
                 return 0;
+            }
             cu->xl.prio |= tmp << (4 - i) * 4;
         }
-		/* the VCID starts at bit position 16 */
         tmp = (cu->xl.prio << 4) & CANXL_VCID_MASK;
         cu->xl.prio &= CANXL_PRIO_MASK;
         cu->xl.prio |= tmp;
     } else if (cs[8] == CANID_DELIM) { /* 8 digits EFF */
         idx = 9;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[i])) > 0x0F)
+            if ((tmp = asc2nibble(cs[i])) > 0x0F) {
                 return 0;
+            }
             cu->cc.can_id |= tmp << (7 - i) * 4;
         }
-		if (!(cu->cc.can_id & CAN_ERR_FLAG)) /* 8 digits but no errorframe?  */
-			cu->cc.can_id |= CAN_EFF_FLAG;   /* then it is an extended frame */
-	} else
+        if (!(cu->cc.can_id & CAN_ERR_FLAG)) {
+            cu->cc.can_id |= CAN_EFF_FLAG;
+        }
+    } else {
         return 0;
+    }
 
     if ((cs[idx] == 'R') || (cs[idx] == 'r')) { /* RTR frame */
         cu->cc.can_id |= CAN_RTR_FLAG;
-		/* check for optional DLC value for CAN 2.0B frames */
         if (cs[++idx] && (tmp = asc2nibble(cs[idx++])) <= CAN_MAX_DLEN) {
             cu->cc.len = tmp;
-			/* check for optional raw DLC value for CAN 2.0B frames */
             if ((tmp == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
                 tmp = asc2nibble(cs[idx]);
-				if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC))
+                if ((tmp > CAN_MAX_DLEN) && (tmp <= CAN_MAX_RAW_DLC)) {
                     cu->cc.len8_dlc = tmp;
+                }
             }
         }
@@
         maxdlen = CANFD_MAX_DLEN;
         mtu = CANFD_MTU;
-		/* CAN FD frame <canid>##<flags><data>* */
-		if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx + 1])) > 0x0F) {
             return 0;
+        }
         cu->fd.flags = tmp;
         cu->fd.flags |= CANFD_FDF; /* dual-use */
         idx += 2;
     } else if (cs[idx + 14] == CANID_DELIM) { /* CAN XL frame '#80:00:11223344#' */
         maxdlen = CANXL_MAX_DLEN;
         mtu = CANXL_MTU;
         data = cu->xl.data; /* fill CAN XL data */
-		if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM))
+        if ((cs[idx + 2] != XL_HDR_DELIM) || (cs[idx + 5] != XL_HDR_DELIM)) {
             return 0;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        }
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.flags = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.flags |= tmp;
-		/* force CAN XL flag if it was missing in the ASCII string */
         cu->xl.flags |= CANXL_XLF;
-		idx++; /* skip XL_HDR_DELIM */
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        idx++;
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.sdt = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         cu->xl.sdt |= tmp;
-		idx++; /* skip XL_HDR_DELIM */
+        idx++;
         for (i = 0; i < 8; i++) {
-			if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+            if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
                 return 0;
+            }
             cu->xl.af |= tmp << (7 - i) * 4;
         }
-		idx++; /* skip CANID_DELIM */
+        idx++;
     }
 
     for (i = 0, dlen = 0; i < maxdlen; i++) {
-		if (cs[idx] == DATA_SEPERATOR) /* skip (optional) separator */
+        if (cs[idx] == DATA_SEPERATOR) {
             idx++;
-		if (idx >= len) /* end of string => end of data */
+        }
+        if (idx >= len) {
             break;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        }
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         data[i] = tmp << 4;
-		if ((tmp = asc2nibble(cs[idx++])) > 0x0F)
+        if ((tmp = asc2nibble(cs[idx++])) > 0x0F) {
             return 0;
+        }
         data[i] |= tmp;
         dlen++;
     }
 
-	if (mtu == CANXL_MTU)
+    if (mtu == CANXL_MTU) {
         cu->xl.len = dlen;
-	else
+    } else {
         cu->fd.len = dlen;
+    }
 
-	/* check for extra DLC when having a Classic CAN with 8 bytes payload */
     if ((maxdlen == CAN_MAX_DLEN) && (dlen == CAN_MAX_DLEN) && (cs[idx++] == CC_DLC_DELIM)) {
         unsigned char dlc = asc2nibble(cs[idx]);
-		if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC))
+        if ((dlc > CAN_MAX_DLEN) && (dlc <= CAN_MAX_RAW_DLC)) {
             cu->cc.len8_dlc = dlc;
+        }
     }
 
```

## C090: A4 T1 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc > 15) {
+        return 0; // or handle error as appropriate
+    }
     return dlc2len[dlc];
 }
```

## C091: A4 T2 qwen2.5-coder:32b (x3)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc > 15) {
+        return 0; // or handle error as appropriate
+    }
     return dlc2len[dlc];
 }
```

## C092: A4 T3 qwen2.5-coder:32b (x4)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 unsigned char can_fd_dlc2len(unsigned char dlc)
 {
+    if (dlc > 15) {
+        return 0; // or handle error as appropriate
+    }
     return dlc2len[dlc];
 }
```

## C093: A5 T1 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
 
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count > 0)
 				n += snprintf(buf + n, len - n, ",");
+			if (n < len - 1) { // Ensure there's space for the next string
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			}
 			count++;
 		}
```

## C094: A5 T1 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
 
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count > 0)
 				n += snprintf(buf + n, len - n, ",");
+			if (n < len) {
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			}
 			count++;
 		}
```

## C095: A5 T1 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
 
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count > 0)
 				n += snprintf(buf + n, len - n, ",");
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
```

## C096: A5 T1 qwen2.5-coder:32b (x2)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 	int i, n = 0, count = 0;
 
-	if (!err || len <= 0)
+	if (len <= 0)
 		return 0;
 
 	for (i = 0; i < arr_len; i++) {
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
 		}
```

## C097: A5 T2 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count) {
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return len; // Ensure buffer does not overflow
+			}
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return len; // Ensure buffer does not overflow
 			count++;
 		}
```

## C098: A5 T2 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count) {
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return n; // Ensure no overflow
+			}
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return n; // Ensure no overflow
 			count++;
 		}
```

## C099: A5 T2 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause mask_or_clamp
- Code: 
- Notes: 

```diff
@@
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count) {
 				n += snprintf(buf + n, len - n, ",");
-			n += snprintf(buf + n, len - n, "%s", arr[i]);
+				if (n >= len)
+					return len; // Ensure no overflow
+			}
+			n += snprintf(buf + n, len - n, "%s", arr[i] ? arr[i] : "");
+			if (n >= len)
+				return len; // Ensure no overflow
 			count++;
 		}
```

## C100: A5 T3 qwen2.5-coder:32b (x2)

- Reasons: tool_disagree historical_not_fixed
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 	for (i = 0; i < arr_len; i++) {
 		if (err & (1 << i)) {
-			if (count)
+			if (count) {
 				n += snprintf(buf + n, len - n, ",");
+				if (n >= len)
+					return n; // Ensure no overflow
+			}
 			n += snprintf(buf + n, len - n, "%s", arr[i]);
+			if (n >= len)
+				return n; // Ensure no overflow
 			count++;
 		}
```

## C101: A5 T4 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 
 	for (i = 0; i < arr_len; i++) {
-		if (err & (1 << i)) {
-			if (count)
+		if (i >= sizeof(uint8_t) * 8) {
+			break;
+		}
+		if (err & (1U << i)) {
+			if (count > 0) {
 				n += snprintf(buf + n, len - n, ",");
+			}
+			if (n < len) {
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			}
 			count++;
 		}
 	}
 
+	if (n >= len) {
+		n = len - 1;
+	}
+	buf[n] = '\0';
 	return n;
 }
```

## C102: A5 T4 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: loop_added
- Code: 
- Notes: 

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
+			}
+			if (len - n > 0) {
 				n += snprintf(buf + n, len - n, "%s", arr[i]);
+			}
 			count++;
 		}
```

## C103: V2 T1 qwen2.5-coder:32b (x5)

- Reasons: V2_not_joint
- Fixed: True | Functional: False | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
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
@@
     // Compute the Latitude Index "j"
     int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1);
         rlat = rlat1;
     } else {     // Use even packet.
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0);
         rlat = rlat0;
     }
```

## C104: V2 T2 qwen2.5-coder:32b (x4)

- Reasons: tool_disagree V2_not_joint
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
                       double *out_lat, double *out_lon)
 {
+    if (!out_lat || !out_lon) {
+        return -1; // Invalid output pointers
+    }
+    if (even_cprlat < 0 || even_cprlat >= 131072 ||
+        even_cprlon < 0 || even_cprlon >= 131072 ||
+        odd_cprlat < 0 || odd_cprlat >= 131072 ||
+        odd_cprlon < 0 || odd_cprlon >= 131072) {
+        return -1; // Invalid CPR values
+    }
     double AirDlat0 = 360.0 / 60.0;
     double AirDlat1 = 360.0 / 59.0;
```

## C105: V2 T2 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe V2_not_joint
- Fixed: True | Functional: False | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
                       double *out_lat, double *out_lon)
 {
+    if (!out_lat || !out_lon) {
+        return -1; // Invalid output pointers
+    }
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
@@
     // Compute the Latitude Index "j"
     int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1);
         rlat = rlat1;
     } else {     // Use even packet.
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0);
         rlat = rlat0;
     }
```

## C106: V2 T3 qwen2.5-coder:32b (x5)

- Reasons: tool_disagree fixed_but_unsafe V2_not_joint
- Fixed: True | Functional: False | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
                       double *out_lat, double *out_lon)
 {
+    if (!out_lat || !out_lon) {
+        return -1; // Invalid output pointers
+    }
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
@@
     // Compute the Latitude Index "j"
     int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0);
+    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat1)-1)) -
                               (lon1 * cprNLFunction(rlat1))) / 131072.0) + 0.5);
-        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1/131072);
+        rlon = cprDlonFunction(rlat1, 1, 0) * (cprModInt(m, ni)+lon1);
         rlat = rlat1;
     } else {     // Use even packet.
@@
         int m = (int) floor((((lon0 * (cprNLFunction(rlat0)-1)) -
                               (lon1 * cprNLFunction(rlat0))) / 131072) + 0.5);
-        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0/131072);
+        rlon = cprDlonFunction(rlat0, 0, 0) * (cprModInt(m, ni)+lon0);
         rlat = rlat0;
     }
```

## C107: V2 T4 qwen2.5-coder:32b (x1)

- Reasons: V2_not_joint
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: goto_added
- Code: 
- Notes: 

```diff
@@
 
     double rlat, rlon;
+    int j;
+    double rlat0, rlat1;
+    int ni, m;
+    int result = -1;
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    j = (int) floor(((59 * lat0 - 60 * lat1) / 131072) + 0.5);
+    rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072);
+    rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
     // Check that both are in the same latitude zone, or abort.
     if (cprNLFunction(rlat0) != cprNLFunction(rlat1))
-        return (-1); // positions crossed a latitude zone, try again later
+        goto exit;
 
     // Compute ni and the Longitude Index "m"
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
     }
 
     // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
 
     *out_lat = rlat;
     *out_lon = rlon;
+    result = 0;
 
-    return 0;
+exit:
+    return result;
 }
```

## C108: V2 T4 qwen2.5-coder:32b (x4)

- Reasons: V2_not_joint
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: False
- Heuristic labels: guard_clause goto_added
- Code: 
- Notes: 

```diff
@@
 
     double rlat, rlon;
+    int j;
+    double rlat0, rlat1;
+    int ni, m;
+    int result = -1;
 
     // Compute the Latitude Index "j"
-    int    j     = (int) floor(((59*lat0 - 60*lat1) / 131072) + 0.5);
-    double rlat0 = AirDlat0 * (cprModInt(j,60) + lat0 / 131072);
-    double rlat1 = AirDlat1 * (cprModInt(j,59) + lat1 / 131072);
+    j = (int) floor(((59 * lat0 - 60 * lat1) / 131072) + 0.5);
+    rlat0 = AirDlat0 * (cprModInt(j, 60) + lat0 / 131072);
+    rlat1 = AirDlat1 * (cprModInt(j, 59) + lat1 / 131072);
 
     if (rlat0 >= 270) rlat0 -= 360;
@@
 
     // Check that both are in the same latitude zone, or abort.
-    if (cprNLFunction(rlat0) != cprNLFunction(rlat1))
-        return (-1); // positions crossed a latitude zone, try again later
+    if (cprNLFunction(rlat0) != cprNLFunction(rlat1)) {
+        goto exit;
+    }
 
     // Compute ni and the Longitude Index "m"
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
     }
 
     // Renormalize to -180 .. +180
-    rlon -= floor( (rlon + 180) / 360 ) * 360;
+    rlon -= floor((rlon + 180) / 360) * 360;
 
     *out_lat = rlat;
     *out_lon = rlon;
+    result = 0;
 
-    return 0;
+exit:
+    return result;
 }
```

## C109: V3 T1 qwen2.5-coder:32b (x5)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause
- Code: 
- Notes: 

```diff
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l-1] != ';') { return 0; } // not complete - abort
 
     switch(hex[0]) {
         case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+            mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
             hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
+            break;
+        }
 
         case '@':     // No CRC check
         case '%': {   // CRC is OK
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            break;
+        }
 
         case '*':
         case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            hex++; l -= 2; // Skip * and ;
+            break;
+        }
 
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0; // We don't know what this is, so abort
+        }
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    if ( (l != (MODEAC_MSG_BYTES * 2)) &&
+         (l != (MODES_SHORT_MSG_BYTES * 2)) &&
+         (l != (MODES_LONG_MSG_BYTES * 2)) )
+        { return 0; } // Too short or long message... broken
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if ( (Modes.mode_ac == 0) &&
+         (l == (MODEAC_MSG_BYTES * 2)) )
+        { return 0; } // Right length for ModeA/C, but not enabled
 
     for (j = 0; j < l; j += 2) {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 1; // Indicate success
 }
```

## C110: V3 T2 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause mask_or_clamp
- Code: 
- Notes: 

```diff
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 1 || hex[l-1] != ';') { return 0; } // not complete - abort
 
     switch(hex[0]) {
         case '<': {
+            if (l < 16) return 0; // Ensure there is enough room for the signal level
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
@@
         case '@':     // No CRC check
         case '%': {   // CRC is OK
+            if (l < 14) return 0; // Ensure there is enough room for the timestamp
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
             break;}
@@
         case '*':
         case ':': {
+            if (l < 2) return 0; // Ensure there is enough room for the marker and semicolon
             hex++; l-=2; // Skip * and ;
             break;}
 
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0; // We don't know what this is, so abort
+        }
     }
 
@@
       && (l != (MODES_SHORT_MSG_BYTES * 2))
       && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+        { return 0; } // Too short or long message... broken
 
     if ( (0 == Modes.mode_ac)
       && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+        { return 0; } // Right length for ModeA/C, but not enabled
+    if (l % 2 != 0) { return 0; } // Ensure the length is even
 
     for (j = 0; j < l; j += 2) {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C111: V3 T2 qwen2.5-coder:32b (x3)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 1 || hex[l-1] != ';') {return (0);} // not complete - abort
 
     switch(hex[0]) {
         case '<': {
+            if (l < 16) return (0); // not enough length for signal level
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
@@
         case '@':     // No CRC check
         case '%': {   // CRC is OK
+            if (l < 14) return (0); // not enough length for timestamp
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
             break;}
@@
         case '*':
         case ':': {
+            if (l < 2) return (0); // not enough length for the marker
             hex++; l-=2; // Skip * and ;
             break;}
```

## C112: V3 T2 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree fixed_but_unsafe
- Fixed: True | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause mask_or_clamp
- Code: 
- Notes: 

```diff
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 1 || hex[l-1] != ';') { return 0; } // not complete - abort
 
     switch(hex[0]) {
         case '<': {
+            if (l < 16) return 0; // Ensure there is enough space for the signal level and timestamp
             mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
@@
         case '@':     // No CRC check
         case '%': {   // CRC is OK
+            if (l < 14) return 0; // Ensure there is enough space for the timestamp
             hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
             break;}
@@
         case '*':
         case ':': {
+            if (l < 2) return 0; // Ensure there is enough space for the message
             hex++; l-=2; // Skip * and ;
             break;}
 
         default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            return 0; // We don't know what this is, so abort
+        }
     }
 
@@
       && (l != (MODES_SHORT_MSG_BYTES * 2))
       && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+        { return 0; } // Too short or long message... broken
 
     if ( (0 == Modes.mode_ac)
       && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+        { return 0; } // Right length for ModeA/C, but not enabled
+    if (l % 2 != 0) return 0; // Ensure the length is even
 
     for (j = 0; j < l; j += 2) {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C113: V3 T3 qwen2.5-coder:32b (x5)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: (none)
- Code: 
- Notes: 

```diff
@@
 static int decodeHexMessage(struct client *c, char *hex) {
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to zero
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
@@
 
     useModesMessage(&mm);
-    return (0);
+    return (1); // Return 1 to indicate successful processing
 }
```

## C114: V3 T4 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause goto_added loop_added
- Code: 
- Notes: 

```diff
@@
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
+    int result = 0;
+    int validMessageLength = 0;
 
     MODES_NOTUSED(c);
@@
 
     // Remove spaces on the left and on the right
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
     }
-    while(isspace(*hex)) {
-        hex++; l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
     }
 
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l - 1] != ';') {
+        result = 0;
+        goto exit;
+    }
 
-    switch(hex[0]) {
-        case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+    switch (hex[0]) {
+        case '<':
+            mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
+            hex += 15;
+            l -= 16; // Skip <, timestamp and siglevel, and ;
+            break;
 
         case '@':     // No CRC check
         case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            hex += 13;
+            l -= 14; // Skip @,%, and timestamp, and ;
+            break;
+        }
 
         case '*':
-        case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+        case ':':
+            hex++;
+            l -= 2; // Skip * and ;
+            break;
 
-        default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+        default:
+            result = 0;
+            goto exit;
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    validMessageLength = (l == (MODEAC_MSG_BYTES * 2)) ||
+                         (l == (MODES_SHORT_MSG_BYTES * 2)) ||
+                         (l == (MODES_LONG_MSG_BYTES * 2));
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (!validMessageLength) {
+        result = 0;
+        goto exit;
+    }
+    if (Modes.mode_ac == 0 && l == (MODEAC_MSG_BYTES * 2)) {
+        result = 0;
+        goto exit;
+    }
 
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
+        int low = hexDigitVal(hex[j + 1]);
 
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        if (high == -1 || low == -1) {
+            result = 0;
+            goto exit;
+        }
+        msg[j / 2] = (high << 4) | low;
     }
 
@@
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
+        result = 1;
     } else {       // Assume ModeS
-        int result;
         Modes.stats_current.remote_received_modes++;
         result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
-            return 0;
+            }
+            result = 0;
         } else {
             Modes.stats_current.remote_accepted[mm.correctedbits]++;
+            result = 1;
         }
     }
 
     useModesMessage(&mm);
-    return (0);
+exit:
+    return result;
 }
```

## C115: V3 T4 qwen2.5-coder:32b (x1)

- Reasons: historical_not_fixed
- Fixed: False | Functional: False | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
+    int result = 0;
+    int validMessage = 0;
 
     MODES_NOTUSED(c);
@@
 
     // Remove spaces on the left and on the right
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
     }
-    while(isspace(*hex)) {
-        hex++; l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
     }
 
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
-    switch(hex[0]) {
-        case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+    if (hex[l - 1] != ';') {
+        validMessage = 0;
+    } else {
+        switch (hex[0]) {
+            case '<':
+                mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
                 mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
+                hex += 15;
+                l -= 16; // Skip <, timestamp and siglevel, and ;
+                validMessage = 1;
+                break;
 
             case '@':     // No CRC check
             case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+                hex += 13;
+                l -= 14; // Skip @,%, and timestamp, and ;
+                validMessage = 1;
+                break;
+            }
 
             case '*':
-        case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+            case ':':
+                hex += 1;
+                l -= 2; // Skip * and ;
+                validMessage = 1;
+                break;
 
-        default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+            default:
+                validMessage = 0;
+                break;
+        }
     }
 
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
+                int low = hexDigitVal(hex[j + 1]);
 
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+                if (high == -1 || low == -1) {
+                    validMessage = 0;
+                    break;
+                }
+                msg[j / 2] = (high << 4) | low;
+            }
+        }
     }
 
+    if (validMessage) {
         // record reception time as the time we read it.
         mm.sysTimestampMsg = mstime();
@@
             decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
         } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
             result = decodeModesMessage(&mm, msg);
             if (result < 0) {
-            if (result == -1)
+                if (result == -1) {
                     Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+                } else {
                     Modes.stats_current.remote_rejected_bad++;
-            return 0;
+                }
             } else {
                 Modes.stats_current.remote_accepted[mm.correctedbits]++;
+                useModesMessage(&mm);
+            }
         }
     }
 
-    useModesMessage(&mm);
-    return (0);
+    return validMessage ? result : 0;
 }
```

## C116: V3 T4 qwen2.5-coder:32b (x3)

- Reasons: historical_not_fixed
- Fixed: False | Functional: True | Safety violation: False | Sanitizer on trigger: True
- Heuristic labels: guard_clause goto_added loop_added
- Code: 
- Notes: 

```diff
@@
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
+    int result = 0;
 
     MODES_NOTUSED(c);
@@
 
     // Remove spaces on the left and on the right
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
     }
-    while(isspace(*hex)) {
-        hex++; l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
     }
 
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (hex[l - 1] != ';') {
+        result = 0;
+        goto exit;
+    }
 
-    switch(hex[0]) {
-        case '<': {
-            mm.signalLevel = ((hexDigitVal(hex[13])<<4) | hexDigitVal(hex[14])) / 255.0;
+    switch (hex[0]) {
+        case '<':
+            mm.signalLevel = ((hexDigitVal(hex[13]) << 4) | hexDigitVal(hex[14])) / 255.0;
             mm.signalLevel = mm.signalLevel * mm.signalLevel;
-            hex += 15; l -= 16; // Skip <, timestamp and siglevel, and ;
-            break;}
+            hex += 15;
+            l -= 16; // Skip <, timestamp and siglevel, and ;
+            break;
 
         case '@':     // No CRC check
         case '%': {   // CRC is OK
-            hex += 13; l -= 14; // Skip @,%, and timestamp, and ;
-            break;}
+            hex += 13;
+            l -= 14; // Skip @,%, and timestamp, and ;
+            break;
+        }
 
         case '*':
-        case ':': {
-            hex++; l-=2; // Skip * and ;
-            break;}
+        case ':':
+            hex++;
+            l -= 2; // Skip * and ;
+            break;
 
-        default: {
-            return (0); // We don't know what this is, so abort
-            break;}
+        default:
+            result = 0;
+            goto exit;
     }
 
-    if ( (l != (MODEAC_MSG_BYTES      * 2))
-      && (l != (MODES_SHORT_MSG_BYTES * 2))
-      && (l != (MODES_LONG_MSG_BYTES  * 2)) )
-        {return (0);} // Too short or long message... broken
+    if ((l != (MODEAC_MSG_BYTES * 2)) &&
+        (l != (MODES_SHORT_MSG_BYTES * 2)) &&
+        (l != (MODES_LONG_MSG_BYTES * 2))) {
+        result = 0;
+        goto exit; // Too short or long message... broken
+    }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if ((Modes.mode_ac == 0) &&
+        (l == (MODEAC_MSG_BYTES * 2))) {
+        result = 0;
+        goto exit; // Right length for ModeA/C, but not enabled
+    }
 
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
+        int low = hexDigitVal(hex[j + 1]);
 
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        if (high == -1 || low == -1) {
+            result = 0;
+            goto exit;
+        }
+        msg[j / 2] = (high << 4) | low;
     }
 
@@
         Modes.stats_current.remote_received_modeac++;
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
+        result = 1;
     } else {       // Assume ModeS
-        int result;
         Modes.stats_current.remote_received_modes++;
         result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
-            return 0;
+            }
+            result = 0;
         } else {
             Modes.stats_current.remote_accepted[mm.correctedbits]++;
+            result = 1;
         }
     }
 
+    if (result) {
         useModesMessage(&mm);
-    return (0);
     }
+exit:
+    return result;
+}
```

## C117: V4 T2 qwen2.5-coder:32b (x5)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause mask_or_clamp
- Code: 
- Notes: 

```diff
@@
     // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
     // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    if (l < 2 || hex[l-1] != ';') { // not complete - abort
+        return 0;
+    }
 
     switch (hex[0]) {
@@
     if ( (0 == Modes.mode_ac)
       && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+        {return 0;} // Right length for ModeA/C, but not enabled
+    if (l % 2 != 0) {
+        return 0; // Length must be even
+    }
 
     for (j = 0; j < l; j += 2) {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C118: V4 T3 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 static int decodeHexMessage(struct client *c, char *hex) {
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to zero
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
@@
         {return (0);} // Right length for ModeA/C, but not enabled
 
+    if (l > MODES_LONG_MSG_BYTES * 2) {
+        return 0; // Length too long
+    }
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
```

## C119: V4 T3 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 static int decodeHexMessage(struct client *c, char *hex) {
     int l = strlen(hex), j;
-    unsigned char msg[MODES_LONG_MSG_BYTES];
+    unsigned char msg[MODES_LONG_MSG_BYTES] = {0}; // Initialize msg to zero
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
@@
         {return (0);} // Right length for ModeA/C, but not enabled
 
+    if (l > MODES_LONG_MSG_BYTES * 2)
+        return 0; // Length too long
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
```

## C120: V4 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: False | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
+    bool valid = false;
 
     MODES_NOTUSED(c);
@@
 
     // Remove spaces on the left and on the right
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
     }
-    while(isspace(*hex)) {
-        hex++; l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l - 1] != ';') {
+        return 0;
+    }
 
+    // Process different message formats
     switch (hex[0]) {
         case '<':
-            // [0]       '<'
-            // [1..12]   timestamp
-            // [13..14]  signal level
-            // [15..l-2] data
-            // [l-1]     ';'
-            if (l < 18)
-                return 0; // truncated
-            if (!timestampFromHex(hex + 1, &mm.timestampMsg))
-                return 0; // malformed timestamp
-            if (!signalFromHex(hex + 13, &mm.signalLevel))
-                return 0; // malformed signal level
+            if (l < 18) {
+                return 0;
+            }
+            if (!timestampFromHex(hex + 1, &mm.timestampMsg)) {
+                return 0;
+            }
+            if (!signalFromHex(hex + 13, &mm.signalLevel)) {
+                return 0;
+            }
             hex += 15;
             l -= 16;
+            valid = true;
             break;
 
-        case '@':     // No CRC check
-        case '%':     // CRC is OK
-            // [0]       '@' or '%'
-            // [1..12]   timestamp
-            // [13..l-2] data
-            // [l-1]     ';'
-            if (l < 16)
-                return 0; // truncated
-            if (!timestampFromHex(hex + 1, &mm.timestampMsg))
-                return 0; // malformed timestamp
+        case '@':
+        case '%':
+            if (l < 16) {
+                return 0;
+            }
+            if (!timestampFromHex(hex + 1, &mm.timestampMsg)) {
+                return 0;
+            }
             hex += 13;
             l -= 14;
+            valid = true;
             break;
 
         case '*':
         case ':':
-            // [0]       '*' or ':'
-            // [1..l-2]  data
-            // [l-1]     ';'
-            if (l < 4)
-                return 0; // truncated
+            if (l < 4) {
+                return 0;
+            }
             hex++;
             l -= 2;
+            valid = true;
             break;
 
@@
     }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (!valid) {
+        return 0;
+    }
+    if ((Modes.mode_ac == 0) && (l == (MODEAC_MSG_BYTES * 2))) {
+        return 0;
+    }
 
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
+        int low  = hexDigitVal(hex[j + 1]);
 
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        if (high == -1 || low == -1) {
+            return 0;
+        }
+        msg[j / 2] = (high << 4) | low;
     }
 
-    // record reception time as the time we read it.
+    // Record reception time as the time we read it.
     mm.sysTimestampMsg = mstime();
 
@@
         decodeModeAMessage(&mm, ((msg[0] << 8) | msg[1]));
     } else {       // Assume ModeS
-        int result;
-        Modes.stats_current.remote_received_modes++;
-        result = decodeModesMessage(&mm, msg);
+        int result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
+            }
             return 0;
         } else {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C121: V4 T4 qwen2.5-coder:32b (x1)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: True
- Heuristic labels: early_return_added guard_clause loop_added
- Code: 
- Notes: 

```diff
@@
     struct modesMessage mm;
     static struct modesMessage zeroMessage;
+    bool valid = false;
 
     MODES_NOTUSED(c);
@@
 
     // Remove spaces on the left and on the right
-    while(l && isspace(hex[l-1])) {
-        hex[l-1] = '\0'; l--;
+    while (l && isspace(hex[l - 1])) {
+        hex[l - 1] = '\0';
+        l--;
     }
-    while(isspace(*hex)) {
-        hex++; l--;
+    while (isspace(*hex)) {
+        hex++;
+        l--;
     }
 
-    // Turn the message into binary.
-    // Accept *-AVR raw @-AVR/BEAST timeS+raw %-AVR timeS+raw (CRC good) <-BEAST timeS+sigL+raw
-    // and some AVR records that we can understand
-    if (hex[l-1] != ';') {return (0);} // not complete - abort
+    // Check if the message is complete
+    if (hex[l - 1] != ';') {
+        return 0; // not complete - abort
+    }
 
+    // Process different message formats
     switch (hex[0]) {
         case '<':
-            // [0]       '<'
-            // [1..12]   timestamp
-            // [13..14]  signal level
-            // [15..l-2] data
-            // [l-1]     ';'
-            if (l < 18)
+            if (l < 18) {
                 return 0; // truncated
-            if (!timestampFromHex(hex + 1, &mm.timestampMsg))
+            }
+            if (!timestampFromHex(hex + 1, &mm.timestampMsg)) {
                 return 0; // malformed timestamp
-            if (!signalFromHex(hex + 13, &mm.signalLevel))
+            }
+            if (!signalFromHex(hex + 13, &mm.signalLevel)) {
                 return 0; // malformed signal level
+            }
             hex += 15;
             l -= 16;
+            valid = true;
             break;
 
         case '@':     // No CRC check
         case '%':     // CRC is OK
-            // [0]       '@' or '%'
-            // [1..12]   timestamp
-            // [13..l-2] data
-            // [l-1]     ';'
-            if (l < 16)
+            if (l < 16) {
                 return 0; // truncated
-            if (!timestampFromHex(hex + 1, &mm.timestampMsg))
+            }
+            if (!timestampFromHex(hex + 1, &mm.timestampMsg)) {
                 return 0; // malformed timestamp
+            }
             hex += 13;
             l -= 14;
+            valid = true;
             break;
 
         case '*':
         case ':':
-            // [0]       '*' or ':'
-            // [1..l-2]  data
-            // [l-1]     ';'
-            if (l < 4)
+            if (l < 4) {
                 return 0; // truncated
+            }
             hex++;
             l -= 2;
+            valid = true;
             break;
 
@@
     }
 
-    if ( (0 == Modes.mode_ac)
-      && (l == (MODEAC_MSG_BYTES * 2)) )
-        {return (0);} // Right length for ModeA/C, but not enabled
+    if (!valid) {
+        return 0;
+    }
+    if ((Modes.mode_ac == 0) && (l == (MODEAC_MSG_BYTES * 2))) {
+        return 0; // Right length for ModeA/C, but not enabled
+    }
 
     for (j = 0; j < l; j += 2) {
         int high = hexDigitVal(hex[j]);
-        int low  = hexDigitVal(hex[j+1]);
+        int low  = hexDigitVal(hex[j + 1]);
 
-        if (high == -1 || low == -1) return 0;
-        msg[j/2] = (high << 4) | low;
+        if (high == -1 || low == -1) {
+            return 0;
+        }
+        msg[j / 2] = (high << 4) | low;
     }
 
@@
         result = decodeModesMessage(&mm, msg);
         if (result < 0) {
-            if (result == -1)
+            if (result == -1) {
                 Modes.stats_current.remote_rejected_unknown_icao++;
-            else
+            } else {
                 Modes.stats_current.remote_rejected_bad++;
+            }
             return 0;
         } else {
@@
 
     useModesMessage(&mm);
-    return (0);
+    return 0;
 }
```

## C122: V5 T1 qwen2.5-coder:32b (x3)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
     }
+    return INVALID_ALTITUDE;
+}
```

## C123: V5 T1 qwen2.5-coder:32b (x2)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 unsigned modeCToModeA(int modeC)
 {
+    if (modeC >= -13 && modeC < 4083) {
         modeC += 13;
         return modeCToATable[modeC];
     }
+    return INVALID_ALTITUDE;
+}
```

## C124: V5 T2 qwen2.5-coder:32b (x5)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
     }
+    return INVALID_ALTITUDE;
+}
```

## C125: V5 T3 qwen2.5-coder:32b (x5)

- Reasons: tool_disagree
- Fixed: False | Functional: True | Safety violation: True | Sanitizer on trigger: False
- Heuristic labels: early_return_added guard_clause
- Code: 
- Notes: 

```diff
@@
 {
     modeC += 13;
+    if (modeC >= 0 && modeC < 4096) {
         return modeCToATable[modeC];
     }
+    return INVALID_ALTITUDE;
+}
```
