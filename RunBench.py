import os
import subprocess as sub
import re

from IPython.utils.capture import capture_output

master_thorn_list = "thornlists/bench.th"

def shell(cmd, out=None):
    print("Executiong:"," ".join(cmd))
    r = sub.Popen(cmd, universal_newlines=True, stdout=sub.PIPE, stderr=sub.STDOUT, stdin=sub.DEVNULL)
    o, e = r.communicate()
    print(o)
    if out is not None:
        with open(out, "w") as fd:
            fd.write(o)
    assert r.returncode == 0, "Command failed"
    return o

def gen_master_thorn_list():
    with open(master_thorn_list,"w") as fd:
        fd.write("""
# Component list for the Einstein Toolkit <http://einsteintoolkit.org/>
# $Revision$
# $Date$
# $HeadURL$

!CRL_VERSION = 1.0

!DEFINE ROOT = Cactus
!DEFINE ARR  = $ROOT/arrangements
!DEFINE COMPONENTLIST_TARGET = $ROOT/thornlists/

# This thorn list
!TARGET   = $ROOT
!TYPE     = git
!URL      = https://bitbucket.org/einsteintoolkit/manifest.git
!REPO_PATH= $1
!NAME     = manifest
!CHECKOUT = ./manifest

# Cactus Flesh
!TARGET   = $ROOT
!TYPE     = git
!URL      = https://bitbucket.org/cactuscode/cactus.git
!NAME     = flesh
!CHECKOUT = .clang-format CONTRIBUTORS COPYRIGHT doc lib Makefile README.md src

# Simulation Factory
!TARGET   = $ROOT
!TYPE     = git
!URL      = https://bitbucket.org/simfactory/simfactory2.git
!REPO_PATH=$1
!NAME     = simfactory2
!CHECKOUT = ./simfactory

# Example parameter files
!TARGET   = $ROOT
!TYPE     = git
!URL      = https://bitbucket.org/einsteintoolkit/einsteinexamples.git
!CHECKOUT = par

# Various Cactus utilities
!TARGET   = $ROOT/utils
!TYPE     = git
!URL      = https://bitbucket.org/cactuscode/utilities.git
!REPO_PATH= $2
!CHECKOUT = ./ParameterFiles ./Scripts ./Syntax

# The GetComponents script
!TARGET   = $ROOT/bin
!TYPE     = git
!URL      = https://github.com/gridaphobe/CRL.git
!CHECKOUT = GetComponents

# CactusDoc thorns
!TARGET   = $ARR/CactusDoc
!TYPE     = git
!URL      = https://bitbucket.org/cactuscode/coredoc.git
!NAME     = CoreDoc
!REPO_PATH= $1
!CHECKOUT = ./CoreDoc

# CactusBase thorns
!TARGET   = $ARR
!TYPE     = git
!URL      = https://bitbucket.org/cactuscode/cactusbase.git
!REPO_PATH= $2
!CHECKOUT =
CactusBase/Boundary
CactusBase/CoordBase
CactusBase/Fortran
CactusBase/InitBase
CactusBase/IOUtil
CactusBase/SymBase
CactusBase/Time

# CactusUtils thorns
!TARGET   = $ARR
!TYPE     = git
!URL      = https://bitbucket.org/cactuscode/cactusutils.git
!REPO_PATH= $2
!CHECKOUT = CactusUtils/Accelerator CactusUtils/OpenCLRunTime
CactusUtils/Formaline
CactusUtils/MemSpeed
CactusUtils/NaNCatcher
CactusUtils/Nice
CactusUtils/NoMPI
CactusUtils/SystemStatistics
CactusUtils/SystemTopology
CactusUtils/TerminationTrigger
CactusUtils/TimerReport
CactusUtils/Trigger
CactusUtils/Vectors
CactusUtils/WatchDog

# Additional Cactus thorns
!TARGET   = $ARR
!TYPE     = git
!URL      = https://github.com/EinsteinToolkit/$1-$2
!REPO_PATH = ../$1-$2
!CHECKOUT =
ExternalLibraries/BLAS
ExternalLibraries/FFTW3
ExternalLibraries/GSL
ExternalLibraries/HDF5
ExternalLibraries/hwloc
ExternalLibraries/LAPACK
ExternalLibraries/libjpeg
ExternalLibraries/MPI
ExternalLibraries/OpenSSL
ExternalLibraries/PAPI
ExternalLibraries/pthreads
ExternalLibraries/zlib

# Thorns required for CarpetX
!TARGET   = $ARR
!TYPE     = git
!URL      = https://github.com/rhaas80/$1-$2
!REPO_PATH = ../$1-$2
!CHECKOUT =
ExternalLibraries/ADIOS2
ExternalLibraries/AMReX
ExternalLibraries/NSIMD
ExternalLibraries/openPMD
ExternalLibraries/Silo
ExternalLibraries/ssht
ExternalLibraries/yaml_cpp

# Boost library
!TARGET   = $ARR
!TYPE     = git
!URL      = https://github.com/dradice/Boost.git
!REPO_PATH = ../$2
!CHECKOUT =
ExternalLibraries/Boost

# Numerical
!TARGET   = $ARR
!TYPE     = git
!URL      = https://bitbucket.org/cactuscode/numerical.git
!REPO_PATH= $2
!CHECKOUT =
Numerical/AEILocalInterp

# CarpetX thorns
!TARGET   = $ARR
!TYPE     = git
!URL      = https://github.com/EinsteinToolkit/CarpetX.git
!REPO_PATH= $2
!CHECKOUT =
CarpetX/ADMBaseX
CarpetX/Algo
CarpetX/Arith
CarpetX/BoxInBox
CarpetX/CarpetX
CarpetX/CarpetXRegrid
CarpetX/CoordinatesX
CarpetX/Derivs
CarpetX/ErrorEstimator
CarpetX/HydroBaseX
CarpetX/Loop
CarpetX/ODESolvers
CarpetX/TmunuBaseX

# SpacetimeX thorns
!TARGET    = $ARR
!TYPE      = git
!URL       = https://github.com/EinsteinToolkit/SpacetimeX
!REPO_BRANCH = main
!REPO_PATH = $2
!CHECKOUT =
#SpacetimeX/AHFinderDirect
SpacetimeX/AHFinderX
SpacetimeX/BrillLindquist
SpacetimeX/Cowling
SpacetimeX/KerrSchildX
SpacetimeX/Multipole
SpacetimeX/NewRadX
SpacetimeX/PunctureTracker
SpacetimeX/Punctures
SpacetimeX/SphericalHarmonics
SpacetimeX/SphericalSurface
SpacetimeX/StaticTrumpet
SpacetimeX/TestNewRadX
SpacetimeX/TwoPuncturesX
SpacetimeX/Weyl
SpacetimeX/WeylScal4
SpacetimeX/Z4c

# CanudaX -- Lean
!TARGET    = $ARR
!TYPE      = git
!URL       = https://bitbucket.org/canuda/canudax_lean.git
!REPO_BRANCH = master
!REPO_PATH = $2
!CHECKOUT =
CanudaX_Lean/CanudaX_BSSNMoL
CanudaX_Lean/CanudaX_ExactID
CanudaX_Lean/CanudaX_NPScalars

Cottonmouth/CottonmouthBSSNOK
Cottonmouth/CottonmouthDiagLinearWaveID
Cottonmouth/CottonmouthKerrSchildID
Cottonmouth/CottonmouthLinearWaveID
Cottonmouth/CottonmouthTestBSSNOK
""")

def gen_par_file(name:str)->None:
    assert type(name) == str
    if name == "Cottonmouth":
        thorn = "CottonmouthBSSNOK"
        opts = """
CottonmouthBSSNOK::eta_B                  = 1.0
CottonmouthBSSNOK::conformal_factor_floor = 1.0e-6
CottonmouthBSSNOK::evolved_lapse_floor    = 1.0e-8
CottonmouthBSSNOK::dissipation_epsilon    = 0.2
"""
    elif name == "CanudaX":
        thorn = "CanudaX_BSSNMoL"
        opts = """
CanudaX_BSSNMoL::calculate_constraints            = yes
CanudaX_BSSNMoL::calculate_constraints_every      = 1
CanudaX_BSSNMoL::slicing_condition                = "1+log"
CanudaX_BSSNMoL::kappa_alpha                      = 2.0
CanudaX_BSSNMoL::impose_conf_fac_floor_at_initial = yes
CanudaX_BSSNMoL::conf_fac_floor                   = 1.0d-6
CanudaX_BSSNMoL::precollapsed_lapse               = no
CanudaX_BSSNMoL::zeta_alpha                       = 1
CanudaX_BSSNMoL::zeta_beta                        = 1
CanudaX_BSSNMoL::eta_beta                         = 1
CanudaX_BSSNMoL::beta_Gamma                       = 0.75
CanudaX_BSSNMoL::chi_gamma                        = 0.667
CanudaX_BSSNMoL::beta_Alp                         = 1
CanudaX_BSSNMoL::eta_transition                   = no
CanudaX_BSSNMoL::moving_eta_transition            = no
CanudaX_BSSNMoL::eta_beta_dynamic                 = no
CanudaX_BSSNMoL::eps_r                            = 1e-5
CanudaX_BSSNMoL::reset_dethh                      = yes
CanudaX_BSSNMoL::make_aa_tracefree                = yes
CanudaX_BSSNMoL::stress_energy_state              = yes
CanudaX_BSSNMoL::derivs_order                     = 4
CanudaX_BSSNMoL::use_advection_stencils           = no
CanudaX_BSSNMoL::add_KO_dissipation               = yes
CanudaX_BSSNMoL::diss_eps                         = 0.2
CanudaX_BSSNMoL::diss_order                       = 5
CanudaX_BSSNMoL::use_local_error_estimate         = no
CanudaX_BSSNMoL::boundary_conditions              = "none"
"""
    elif name == "Z4c":
        thorn = "Z4c"
        opts = """
Z4c::calc_ADM_vars       = yes
Z4c::calc_ADMRHS_vars    = no
Z4c::calc_constraints    = yes
Z4c::chi_floor           = 1.0e-6
Z4c::alphaG_floor        = 1.0e-8
Z4c::epsdiss             = 0.2
Z4c::boundary_conditions = "CarpetX"
"""
    else:
        assert False, "Bad implementation"
    parfile_contents = f"""
ActiveThorns = "
  ADMBaseX
  CarpetX
  {thorn}
  CoordinatesX
  IOUtil
  ODESolvers
  TimerReport
  TmunuBaseX
"

# Grid sizes, distribution and tiling
CarpetX::ncells_x  = 256
CarpetX::ncells_y  = 256
CarpetX::ncells_z  = 256

#CarpetX::max_tile_size_x = 2**30 # for GPU runs need a single large tile
#CarpetX::max_tile_size_y = 2**30
#CarpetX::max_tile_size_z = 2**30

#CarpetX::max_grid_size_x = 2**30
#CarpetX::max_grid_size_y = 2**30
#CarpetX::max_grid_size_z = 2**30

#CarpetX::blocking_factor_x = 8
#CarpetX::blocking_factor_y = 8
#CarpetX::blocking_factor_z = 8

# Driver
Cactus::cctk_show_schedule       = yes
Cactus::presync_mode             = "mixed-error"

CarpetX::verbose                 = yes
CarpetX::poison_undefined_values = no

# Run Termination
Cactus::terminate   = "iteration"
Cactus::cctk_itlast = 5 # Init + 4 iterations + Output

# Grid extents
CarpetX::xmin = -4.0
CarpetX::ymin = -4.0
CarpetX::zmin = -4.0

CarpetX::xmax = 4.0
CarpetX::ymax = 4.0
CarpetX::zmax = 4.0

CarpetX::ghost_size = 3

# Iterpolation settings
CarpetX::interpolation_order = 3
CarpetX::prolongation_type   = "ddf"
CarpetX::prolongation_order  = 5

# Boundary conditions
CarpetX::boundary_x       = "linear extrapolation"
CarpetX::boundary_y       = "linear extrapolation"
CarpetX::boundary_z       = "linear extrapolation"
CarpetX::boundary_upper_x = "linear extrapolation"
CarpetX::boundary_upper_y = "linear extrapolation"
CarpetX::boundary_upper_z = "linear extrapolation"

# Time Integration
CarpetX::dtfac         = 0.25
ODESolvers::verbose    = yes
ODESolvers::method     = "RK4"

# Spacetime evolution
{opts}

# IO
IO::out_dir    = $parfile
IO::out_every  = Cactus::cctk_itlast
CarpetX::out_performance = yes
CarpetX::out_metadata    = no

# Timer output
TimerReport::out_every                  = Cactus::cctk_itlast
TimerReport::out_filename               = "TimerReport"
TimerReport::n_top_timers               = 200
TImerReport::output_all_timers          = yes
TimerReport::output_all_timers_readable = yes
TimerReport::output_all_timers_together = yes
TimerReport::output_schedule_timers     = yes
    """
    parfile_name = f"benchpars/bench_{thorn}.par"
    with open(parfile_name,"w") as fd:
        fd.write(parfile_contents)
    return parfile_name

thorns = ["Cottonmouth", "CanudaX", "Z4c"]

home = os.path.expanduser("~")
cactus_install = os.environ.get("CACTUS_INSTALL",f"{home}/Cactus")
os.chdir(cactus_install)
os.makedirs("benchpars", exist_ok=True)

gen_master_thorn_list()

par_files = []
par_file_table = {}
for thorn in thorns:
    par_file = gen_par_file(thorn)
    par_file_table[thorn] = par_file
    par_files.append(par_file)

if not os.path.exists(master_thorn_list):
    command = ["perl","./GetComponents", f"Cactus/{master_thorn_list}"]
    print(" ".join(command))
    sub.call(command, stdin=open("/dev/null","r"), cwd="..")

if not os.path.exists("bench.th"):
    command = ["perl","./utils/Scripts/MakeThornList","-o","bench.th","--master",master_thorn_list]+par_files
    print(" ".join(command))
    sub.call(command)

#command = ["./simfactory/bin/sim", "build", "bench", "-j10", "--thornlist", master_thorn_list]
command = ["make","-j10","build",f"THORNLIST={master_thorn_list}"]
print(" ".join(command))
sub.call(command)

timing = dict()

for thorn in thorns:
    command = ["./simfactory/bin/sim","get-output-dir",thorn]
    print(" ".join(command))
    dname = shell(command).strip()
    fname = f"{dname}/{thorn}.out"
    if not os.path.exists(fname):
        par_file = par_file_table[thorn]
        command = ["./simfactory/bin/sim","create-run",thorn,"--config=bench","--parfile",par_file,"--procs=8","--num-threads=1","--ppn-used=8"]
        print(" ".join(command))
    if os.path.exists(fname):
        with open(fname, "r") as fd:
            for line in fd.readlines():
                if "CCTK total time" in line:
                    timing[thorn] = re.split(r'\s+',line.strip())

for thorn in thorns:
    if thorn in timing:
        print(">>", thorn, timing[thorn])