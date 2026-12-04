/* GPL-3.0-only: oracle uses unchanged preserved host, never a shipping target. */
#define main donor_main
#include "../vendor/melodee/tests/hostsim.c"
#undef main
static void fixture_init(unsigned preset){host_tracks_init();host_preset(trk,ENGI_ANIMATE,preset);for(unsigned i=1;i<NPART;i++)host_preset(&trk[i],ENGI_ANIMATE,0);
#ifdef AF_REFERENCE_MASTER_ATTENUATION
 /* Match the owner's revised pre-limiter -12 dB output. Keep the
  * unchanged donor and original oracle available when this flag is absent. */
 song.master_q12=1024;
#endif
}
#include "bridge_fixture.h"
