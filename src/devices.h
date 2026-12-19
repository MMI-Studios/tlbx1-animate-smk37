/* SPDX-License-Identifier: GPL-3.0-only */
#pragma once
#include <stdint.h>
typedef struct {uint8_t gate[68],grain[14];} af_devices;
void af_devices_save(af_devices*);
int af_devices_valid(const af_devices*);
void af_devices_load(const af_devices*);
void af_devices_factory(unsigned);
unsigned af_budget(void);
void af_budget_set(unsigned);
extern void (*ab_insert)(int32_t*,int32_t*,int32_t*,unsigned);
