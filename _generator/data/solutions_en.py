# -*- coding: utf-8 -*-
"""English solution copy for the /en/ site (feature points + full body for zhongpin / andian)."""

SOLUTIONS_EN = {
    'bianpin': {
        'export-test': {
            'en_points': [
                ('One-touch grid switching', 'Preset 110/120/127/220/230/240 V with 50/60 Hz combinations — no rewiring.'),
                ('±10% voltage variation test', '0–300 V soft ramp-up and ramp-down profiles with automatic cycling.'),
                ('Isolated clean supply', 'Output isolation transformer reduces mains interference on test results.'),
                ('Traceable test data', 'RS485/LAN upload of voltage, current and frequency records for test reports.'),
            ],
        },
        'motor-test': {
            'en_points': [
                ('Point-by-point voltage control', '0–520 V continuously adjustable for no-load tests and 110% over-voltage checks.'),
                ('50/60 Hz changeover', 'Switch the usual transformer no-load and load-loss test frequencies at one touch.'),
                ('Soft start', 'Limits inductive inrush current and protects both the test object and the power supply.'),
                ('Capacitive and inductive load matching', 'Capacity reserve is set by load power factor for accurate sizing.'),
            ],
        },
        'aerospace-400hz': {
            'en_points': [
                ('115/200 V · 400 Hz', 'Three-phase four-wire medium-frequency output with frequency stability ≤ 0.01%.'),
                ('Static conversion replaces motor-generators', 'No rotating parts, low noise, high efficiency and minimal maintenance.'),
                ('Ground support accessories', 'Trailer, cable reel, aviation plug and rain cover available as required.'),
                ('1–300 kVA capacity', 'Covers everything from component testing to full-aircraft ground power.'),
            ],
        },
        'shore-power': {
            'en_points': [
                ('50/60 Hz conversion', 'Adapts port mains to the ship system when frequencies differ.'),
                ('Ship-to-shore isolation', 'Isolation transformer output protects hull and personnel.'),
                ('30–500 kVA', 'Covers inland vessels, coastal ships and ocean-going ships at berth.'),
                ('Port-ready options', 'Containerised or mobile units, ship-to-shore plugs and cable reels.'),
            ],
        },
        'pv-storage-test': {
            'en_points': [
                ('Wide frequency and voltage range', '45–500 Hz and 0–520 V cover grid-code frequency and voltage deviations.'),
                ('50-step sequences', 'Automatic voltage/frequency cycling and protection-threshold sweeps.'),
                ('Data upload', 'Real-time voltage, frequency and current over LAN / RS485.'),
                ('High-power scalability', 'Above 100 kVA choose cabinet or modular parallel units.'),
            ],
        },
        'lab-test': {
            'en_points': [
                ('Low-harmonic isolated output', 'THD ≤ 2% with output isolation, free from mains pollution.'),
                ('Programmable and repeatable', 'Recall preset conditions for consistent test runs.'),
                ('Multiple form factors', 'Bench, upright, rack-mount and cabinet versions to suit lab space.'),
                ('Data interfaces', 'RS485 / LAN connection to host PCs and test software.'),
            ],
        },
        'medical-it': {
            'en_points': [
                ('Regulated voltage and frequency', 'Voltage stability ≤ ±0.5% and frequency stability ≤ 0.01%.'),
                ('Isolated output', 'Isolation transformer output reduces common-mode noise and leakage risk.'),
                ('Pure sine wave', 'THD ≤ 2% for precision instruments and audio-visual equipment.'),
                ('Dual purpose', 'Day-to-day regulated supply plus export-grid simulation testing.'),
            ],
        },
        'production-line': {
            'en_points': [
                ('Continuous duty', 'Busbar output and forced-air or water cooling for 7×24 h burn-in.'),
                ('Remote monitoring', 'RS485 / Ethernet connection to burn-in rooms or MES systems.'),
                ('Modular redundancy', 'NH-HM N+1 configuration keeps the line running during single-cabinet service.'),
                ('Per-station configuration', 'Single-phase units for independent setting; three-phase high-power for whole-line supply.'),
            ],
        },
    },
    'zhongpin': {
        'aviation-ground': {
            'en_points': [
                ('Static conversion replaces motor-generators', 'High efficiency, low noise and no rotating wear.'),
                ('Trailer mobility', 'Moves easily between aircraft stands.'),
                ('115/200 V 400 Hz', 'Three-phase four-wire output with fine voltage and frequency adjustment.'),
            ],
            'en_body': [
                'Fixed stands and hangars use the upright NH-ZP cabinet (5–120 kVA), one unit per stand. Aprons and field support use the trailer-mounted NH-ZG aviation ground static power supply (10–120 kVA) with rain cover, cable reel and aviation plug selected to match the aircraft interface.',
                'Size the unit from the total power of systems energised at the same time with a 1.2× margin: 30–60 kVA is usually sufficient for pre-flight and post-flight checks, while 90–180 kVA is recommended for full-aircraft energisation and large airborne-system tests.',
            ],
        },
        'avionics-test': {
            'en_points': [
                ('Rack-mount integration', '19-inch standard chassis fits avionics test cabinets.'),
                ('Multiple independent outputs', 'NH-ZM can provide 2–4 channels with independent settings.'),
                ('Remote control', 'RS485 standard; LAN optional.'),
            ],
            'en_body': [
                'For test benches and cabinet integration, choose the NH-ZR rack-mount 400 Hz supply (1–10 kVA, 19-inch 2U/3U/4U); several units can sit side by side in one test cabinet. For higher power or multiple independent feeds, select the NH-ZM defence medium-frequency power cabinet (30–180 kVA, 1–4 outputs).',
                'Where voltage and frequency variation must be simulated, choose models that support remote setpoints and data readback over RS485 / LAN to the test software.',
            ],
        },
        'defence-radar': {
            'en_points': [
                ('Multiple outputs', '2–4 independent 400 Hz outputs.'),
                ('Remote monitoring', 'Voltage, current, power and alarm data uploaded remotely.'),
                ('Environmental options', 'Dust and moisture protection, heating/dehumidification and vibration hardening available.'),
            ],
            'en_body': [
                'Test stations and repair depots can use the NH-ZM defence medium-frequency power cabinet, with several 400 Hz outputs in one enclosure, independent voltage, current limit and on/off control per channel, audible/visual alarms and a remote monitoring interface. Vehicle or shelter installations can specify vibration hardening and heating/dehumidification.',
                'For component-level testing choose the NH-ZR rack-mount 400 Hz supply or the NH-ZP upright cabinet.',
            ],
        },
        'naval-marine': {
            'en_points': [
                ('Ship-to-shore isolation', 'Isolation transformer output.'),
                ('Quay deployment', 'Cabinet or trailer versions selected for the site.'),
                ('10–120 kVA capacity', 'Covers typical 400 Hz on-board loads.'),
            ],
            'en_body': [
                'Quays and docks use the NH-ZP upright cabinet or NH-ZG trailer unit, with output isolated from the shore grid by an isolation transformer. Size for the ship 400 Hz load with a 1.2× margin; 30–120 kVA is common.',
                'Where a test site needs both 50/60 Hz and 400 Hz supply, combine the 400 Hz unit with a three-phase programmable frequency converter.',
            ],
        },
    },
    'andian': {
        'port-quay': {
            'en_points': [
                ('Configured to the berth', 'Cabinet, containerised or mobile version selected for berth conditions.'),
                ('Ship-to-shore isolation', 'Isolation transformer output for safety.'),
                ('Metering and monitoring', 'Optional kWh meters and remote monitoring.'),
            ],
            'en_body': [
                'A quay shore power system comprises the shore power supply, ship-to-shore connection (socket box/plug, cable reel), metering and monitoring. The converter changes the port 50 Hz grid to the ship 60 Hz standard, with 400/440 V three-phase four-wire output.',
                'Permanent berths use the cabinet (NH-SA, 30–315 kVA) or containerised station (NH-SB, 200–1000 kVA); mobile units (NH-SC, 50–250 kVA) suit retrofit transition periods or temporary berths. Capacity is set by the ship auxiliary load and the number of ships berthed at the same time.',
            ],
        },
        'shipyard': {
            'en_points': [
                ('Flexible relocation', 'Mobile supply follows the work station.'),
                ('Dual standard', 'NH-SV with selectable 50/60 Hz.'),
                ('Load-shock resistance', 'Soft start and multiple protection functions.'),
            ],
            'en_body': [
                'Shipyards commonly use 440 V/60 Hz or 380 V/50 Hz depending on vessel type and build contract. The mobile shore power unit (NH-SC) moves between dock edge and outfitting quay; fixed positions use the cabinet (NH-SA) or containerised unit (NH-SB).',
                'When mooring and outfitting trials require voltage and frequency adjustment to the test plan, add the marine frequency converter (NH-SV, selectable 50/60 Hz and continuously adjustable voltage).',
            ],
        },
        'inland-water': {
            'en_points': [
                ('Compact multi-berth solution', '30–160 kVA integrated cabinet, one unit per berth.'),
                ('Multiple ship types', 'Adjustable output voltage with 50/60 Hz selection.'),
                ('Simple operation', 'Ship-to-shore plug and cable reel — plug in and use.'),
            ],
            'en_body': [
                'Small and medium inland and coastal vessels mostly use 380 V/50 Hz or 440 V/60 Hz, with auxiliary loads typically from tens of kW to about 200 kW. A single berth can use the NH-SA 30–160 kVA integrated cabinet; multiple berths can be served by a centralised containerised unit or mobile units allocated by zone.',
                'Output voltage is continuously adjustable at 400/440 V and frequency selectable at 60 Hz (or 50 Hz) to suit different vessels; with the ship-to-shore plug and cable reel, the crew can connect and use it directly.',
            ],
        },
        'ship-test': {
            'en_points': [
                ('Voltage and frequency adjustment', '50/60 Hz selectable and voltage continuously adjustable.'),
                ('Test records', 'Meter display or communication interface readout.'),
                ('Expandable capacity', 'Cabinet or containerised configuration to whole-ship load.'),
            ],
            'en_body': [
                'Test plans usually require checking operating current, temperature rise and rotation direction of motors, pumps, fans, air conditioning and navigation equipment at different voltages and frequencies. The NH-SV marine frequency converter provides selectable 50/60 Hz output and continuously adjustable 400/440 V for voltage and frequency tests.',
                'For larger whole-ship load tests choose the NH-SA cabinet or NH-SB containerised shore power supply; voltage, current and frequency can be recorded from the meters or communication interface during testing.',
            ],
        },
    },
}
