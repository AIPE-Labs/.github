<div align="center">

# AIPE Labs

### AI for Power Engineering

**Open, provenance-tracked data and tools for power-electronics design, for engineers and for AI agents.**

[Website](https://aipel.co.uk/) · [How to start](https://aipel.co.uk/start/) · [Hub](https://aipel.co.uk/hub/) · [Academy](https://aipel.co.uk/academy/) · [Frontiers](https://aipel.co.uk/frontiers/) · [For AI agents: llms.txt](https://aipel.co.uk/llms.txt) · [中文](https://aipel.co.uk/zh/)

</div>

---

## What is AIPE?

**AIPE (AI for Power Engineering)** is a set of independent, inspectable engineering capabilities: standardised component data, analytical design tools, circuit and field simulation, CAD and PCB generation, and a workflow engine that connects them into one converter design flow. Power electronics is the first domain; power systems and renewable energy are within the wider scope.

Three things hold everywhere:

- **Every capability works on its own.** Install one repository and use it without the others.
- **Every number has a source.** Data records carry their origin and rights; results carry their inputs, assumptions and the kind of evidence behind them.
- **Two audiences.** Each capability has a command line and documentation for people, and a machine-readable description for AI agents.

## Start here

Each released repository declares one install line, one self-test and one first command. The Registry re-runs install and self-test in a clean environment and publishes the result:

**[aipel.co.uk/start](https://aipel.co.uk/start/)** lists, for every capability, the exact lines for its current release and the date they were last verified.

For example, the magnetics data:

```bash
python -m pip install aipe-magnetics-database
aipe-magnetics-db measurements find --material "TDK N87" --quantity core_loss -f "100 kHz" -t "90 degC"
```

AI agents start from [llms.txt](https://aipel.co.uk/llms.txt) (tasks and how to start), [aipe.json](https://aipel.co.uk/aipe.json) (the full index) or [aipe.md](https://aipel.co.uk/aipe.md) (the same index as text). Most command-line tools answer `describe` with one JSON object.

## The converter design flow

These repositories are **graduated**: they live in this organisation, have a tagged release, the MIT licence, passing tests, a valid capability manifest and a verified start. The Registry pins each one at a released commit.

```mermaid
flowchart TB
  subgraph flow["Run by AIPE-Workflows"]
    SPEC(["Specification"])
    ED["Electrical Design<br/>operating point, stresses"]
    SDB[("Semiconductor<br/>Database")]
    MDB[("Magnetics<br/>Database")]
    MD["Magnetics Design<br/>transformer, inductor"]
    TD["Thermal Design<br/>temperatures, cooling"]
    FS["Field Simulation<br/>finite-element check"]
    CAD["CAD Agent<br/>3D geometry"]
    PCB["PCB Agent<br/>boards"]

    SPEC --> ED
    ED --> SDB
    ED --> MD
    MDB --> MD
    SDB --> TD
    MD --> TD
    MD --> FS
    TD --> FS
    TD --> CAD
    FS --> CAD
    CAD --> PCB
  end

  subgraph base["Shared by every step"]
    CORE["Core<br/>schemas, units, evidence"]
    REG["Registry<br/>index, verified starts"]
    SKILLS["Simulation Skills<br/>procedures"]
  end

  PCB ~~~ REG
```

| Step | Repository | What it does |
| :-- | :-- | :-- |
| Shared contracts | [AIPE-Core](https://github.com/AIPE-Labs/AIPE-Core) | Engineering State and Component Stress schemas, SI units, evidence conventions and a validator. Runs no solver. |
| Index | [AIPE-Registry](https://github.com/AIPE-Labs/AIPE-Registry) | The index of all capabilities: validates manifests, pins releases, checks that each start still works. Runs no engineering tool. |
| Circuit | [AIPE-Electrical-Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design) | Operating point, stresses and waveforms per topology, with circuit simulation as a cross-check. |
| Devices | [AIPE-Semiconductor-Database](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database) | Power semiconductor records with curves in SI units, source rights and loss evaluation in a switch position. |
| Magnetic data | [AIPE-Magnetics-Database](https://github.com/AIPE-Labs/AIPE-Magnetics-Database) | Magnetic materials, cores and measured loss data with provenance. |
| Magnetics | [AIPE-Magnetics-Design](https://github.com/AIPE-Labs/AIPE-Magnetics-Design) | Transformer and inductor design with loss models and stated validity ranges. |
| Thermal | [AIPE-Thermal-Design](https://github.com/AIPE-Labs/AIPE-Thermal-Design) | Junction, case and sink temperatures of the switches and their cooling, independent of topology. |
| Simulation practice | [AIPE-Simulation-Skills](https://github.com/AIPE-Labs/AIPE-Simulation-Skills) | Written procedures for circuit simulation, control analysis and related tools. |
| Fields | [AIPE-Field-Simulation](https://github.com/AIPE-Labs/AIPE-Field-Simulation) | Reproducible finite-element workflows with Gmsh and Elmer for thermal and magnetic problems. |
| Geometry | [AIPE-CAD-Agent](https://github.com/AIPE-Labs/AIPE-CAD-Agent) | Parametric FreeCAD models of transformers, heat sinks and converter assemblies. |
| Boards | [AIPE-PCB-Agent](https://github.com/AIPE-Labs/AIPE-PCB-Agent) | KiCad automation: schematics, placement, routing and rule checks for converter boards. |
| The whole flow | [AIPE-Workflows](https://github.com/AIPE-Labs/AIPE-Workflows) | Runs the specialist tools as a checkpointed task graph and applies verification gates. |

The reference example is a **10 kW dual-active-bridge converter (800 V to 400 V, 100 kHz, single-phase-shift modulation)** in [AIPE-Workflows](https://github.com/AIPE-Labs/AIPE-Workflows).

## Around the design flow

These are not part of the converter design flow and are still **incubating**: they may change or move.

| Repository | What it is |
| :-- | :-- |
| [AIPE-Academy](https://github.com/FulongLi/AIPE-Academy) | Curriculum for power and energy engineering with reproducible labs. |
| [AIPE-Sketcher](https://github.com/FulongLi/AIPE-Sketcher) | Circuit schematics as checked SVG drawings from an explicit circuit description. |
| [AIPE-IEEE-Paper-Agent](https://github.com/FulongLi/AIPE-IEEE-Paper-Agent) | Evidence-linked research planning and manuscript preparation. |
| [AIPE-Doc](https://github.com/AIPE-Labs/AIPE-Doc) | Document and slide templates. |
| [Open engineering tool catalogue](https://github.com/FulongLi/awesome-open-source-power-electronics) | Curated list of external open-source tools for power electronics. |
| [Website source](https://github.com/FulongLi/Spirit-Connect-AIPE-Labs) | [aipel.co.uk](https://aipel.co.uk/), built from the Registry's index. |

## What the results do and do not show

These are research and engineering software prototypes. A software check, an analytical result, a numerical simulation and a laboratory measurement are different kinds of evidence, and every tool says which one it gives. A workflow that passes its software checks does **not** establish a manufactured, measured or safety-certified converter. Device ratings, insulation, protection, EMI, thermal limits and final hardware decisions need engineering assessment and physical testing.

## Tell us what you need

Requests for features and data, corrections and experience reports are collected in **[AIPE-Community](https://github.com/AIPE-Labs/AIPE-Community)**. A problem with one specific tool is best reported as an issue in that tool's repository.

## Licences

- **Code:** MIT in every graduated repository.
- **AIPE's own data layer:** CC BY 4.0.
- **Third-party data:** keeps the licence of its source; each record names its source and rights.
- **Incubating repositories:** check each repository; not all have declared a licence yet.
- The name AIPE is not licensed with the code or data.

## Principles

**Physics before presentation.** Explicit assumptions, SI units and stated validity limits.<br>
**Evidence before claims.** Calculations, simulations, software checks and measurements are kept apart.<br>
**Composable by design.** Standalone capabilities with versioned interfaces.<br>
**Human accountability.** AI assists engineering judgement; it does not replace design review or safety responsibility.

---

<div align="center">

**AIPE Labs** · a direction within Spirit Connect<br>
Cardiff, United Kingdom · [aipel.co.uk](https://aipel.co.uk/) · [Contact](https://aipel.co.uk/contact/)

</div>
