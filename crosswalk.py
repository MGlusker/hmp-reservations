"""Target-group crosswalk for HMP reservations vs. final FEC spend.

Each cycle defines target groups. A group = one or more districts that share
an early-reservation market (or multiple markets). Markets that serve multiple
target districts create a cluster; that cluster is one group.

For each district within a group we tag:
  - incumbent_party: party holding the seat going into the cycle (D/R/O=open)
  - incumbent_name: best-effort name ('' if open)
  - race_type: 'Offensive' (flip R→D), 'Defensive' (hold D), 'Open' (no incumbent)

Where we're unsure or the user should audit, we flag with `audit: True`.
Un-reserved districts (HMP spent final $, no early reservation market)
get their own stub group named 'UNRESERVED: <district>'.
"""

# Structure:
# groups[cycle] = list of {
#   'name': str,               # display label
#   'markets': [str],          # markets from reservations CSV (empty if un-reserved)
#   'districts': [             # districts covered
#     {'state': 'NY', 'district': '19',
#      'incumbent_party': 'R', 'incumbent_name': 'Faso',
#      'race_type': 'Offensive', 'audit': False}
#   ]
# }

GROUPS = {
    2018: [
        {'name': 'NYC+Albany cluster', 'markets': ['Albany', 'New York City'],
         'districts': [
             {'state': 'NY', 'district': '19', 'incumbent_party': 'R', 'incumbent_name': 'Faso', 'race_type': 'Offensive'},
             {'state': 'NY', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Zeldin', 'race_type': 'Offensive'},
             {'state': 'NJ', 'district': '05', 'incumbent_party': 'D', 'incumbent_name': 'Gottheimer', 'race_type': 'Defensive'},
             {'state': 'NJ', 'district': '07', 'incumbent_party': 'R', 'incumbent_name': 'Lance', 'race_type': 'Offensive'},
             {'state': 'NJ', 'district': '11', 'incumbent_party': 'R', 'incumbent_name': 'Frelinghuysen (open)', 'race_type': 'Offensive'},
         ]},
        {'name': 'ME-02', 'markets': ['Bangor', 'Portland', 'Presque Isle'],
         'districts': [{'state': 'ME', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Poliquin', 'race_type': 'Offensive'}]},
        {'name': 'IA-01', 'markets': ['Cedar Rapids'],
         'districts': [{'state': 'IA', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Blum', 'race_type': 'Offensive'}]},
        {'name': 'TX-32', 'markets': ['Dallas-Ft. Worth'],
         'districts': [{'state': 'TX', 'district': '32', 'incumbent_party': 'R', 'incumbent_name': 'Sessions', 'race_type': 'Offensive'}]},
        {'name': 'CO-06', 'markets': ['Denver'],
         'districts': [{'state': 'CO', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Coffman', 'race_type': 'Offensive'}]},
        {'name': 'IA-03', 'markets': ['Des Moines'],
         'districts': [{'state': 'IA', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Young', 'race_type': 'Offensive'}]},
        {'name': 'MI-11', 'markets': ['Detroit'],
         'districts': [{'state': 'MI', 'district': '11', 'incumbent_party': 'R', 'incumbent_name': 'Trott (open)', 'race_type': 'Offensive'}]},
        {'name': 'TX-07', 'markets': ['Houston'],
         'districts': [{'state': 'TX', 'district': '07', 'incumbent_party': 'R', 'incumbent_name': 'Culberson', 'race_type': 'Offensive'}]},
        {'name': 'KS-03', 'markets': ['Kansas City'],
         'districts': [{'state': 'KS', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Yoder', 'race_type': 'Offensive'}]},
        {'name': 'MI-08', 'markets': ['Lansing'],
         'districts': [{'state': 'MI', 'district': '08', 'incumbent_party': 'R', 'incumbent_name': 'Bishop', 'race_type': 'Offensive'}]},
        {'name': 'NV-03+NV-04', 'markets': ['Las Vegas'],
         'districts': [
             {'state': 'NV', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Rosen (open)', 'race_type': 'Defensive'},
             {'state': 'NV', 'district': '04', 'incumbent_party': 'R', 'incumbent_name': 'Kihuen (open)', 'race_type': 'Offensive', 'audit': True},
         ]},
        {'name': 'KY-06', 'markets': ['Lexington'],
         'districts': [{'state': 'KY', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Barr', 'race_type': 'Offensive'}]},
        {'name': 'LA cluster (CA-25/39/45/48)', 'markets': ['Los Angeles'],
         'districts': [
             {'state': 'CA', 'district': '25', 'incumbent_party': 'R', 'incumbent_name': 'Knight', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '39', 'incumbent_party': 'R', 'incumbent_name': 'Royce (open)', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '45', 'incumbent_party': 'R', 'incumbent_name': 'Walters', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '48', 'incumbent_party': 'R', 'incumbent_name': 'Rohrabacher', 'race_type': 'Offensive'},
         ]},
        {'name': 'NH-01', 'markets': ['Manchester/Boston'],
         'districts': [{'state': 'NH', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Shea-Porter (open)', 'race_type': 'Defensive'}]},
        {'name': 'Miami cluster (FL-25/26/27)', 'markets': ['Miami'],
         'districts': [
             {'state': 'FL', 'district': '25', 'incumbent_party': 'R', 'incumbent_name': 'Diaz-Balart', 'race_type': 'Offensive'},
             {'state': 'FL', 'district': '26', 'incumbent_party': 'R', 'incumbent_name': 'Curbelo', 'race_type': 'Offensive'},
             {'state': 'FL', 'district': '27', 'incumbent_party': 'R', 'incumbent_name': 'Ros-Lehtinen (open)', 'race_type': 'Offensive'},
         ]},
        {'name': 'MN-02+MN-03', 'markets': ['Minneapolis'],
         'districts': [
             {'state': 'MN', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Lewis', 'race_type': 'Offensive'},
             {'state': 'MN', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Paulsen', 'race_type': 'Offensive'},
         ]},
        {'name': 'NE-02', 'markets': ['Omaha'],
         'districts': [{'state': 'NE', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Bacon', 'race_type': 'Offensive', 'audit': True, 'notes': 'Not in FEC file; reservation may have been cancelled.'}]},
        {'name': 'FL-06+FL-07', 'markets': ['Orlando'],
         'districts': [
             {'state': 'FL', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'DeSantis (open)', 'race_type': 'Offensive'},
             {'state': 'FL', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Murphy', 'race_type': 'Defensive'},
         ]},
        {'name': 'NJ-03+PA-07', 'markets': ['Philadelphia'],
         'districts': [
             {'state': 'NJ', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'MacArthur', 'race_type': 'Offensive'},
             {'state': 'PA', 'district': '07', 'incumbent_party': 'R', 'incumbent_name': 'Dent (open, new map)', 'race_type': 'Offensive'},
         ]},
        {'name': 'AZ-01', 'markets': ['Phoenix'],
         'districts': [{'state': 'AZ', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': "O'Halleran", 'race_type': 'Defensive'}]},
        {'name': 'CA-10', 'markets': ['Sacramento'],
         'districts': [{'state': 'CA', 'district': '10', 'incumbent_party': 'R', 'incumbent_name': 'Denham', 'race_type': 'Offensive'}]},
        {'name': 'TX-23', 'markets': ['San Antonio'],
         'districts': [{'state': 'TX', 'district': '23', 'incumbent_party': 'R', 'incumbent_name': 'Hurd', 'race_type': 'Offensive'}]},
        {'name': 'CA-49', 'markets': ['San Diego'],
         'districts': [{'state': 'CA', 'district': '49', 'incumbent_party': 'R', 'incumbent_name': 'Issa (open)', 'race_type': 'Offensive'}]},
        {'name': 'WA-08', 'markets': ['Seattle'],
         'districts': [{'state': 'WA', 'district': '08', 'incumbent_party': 'R', 'incumbent_name': 'Reichert (open)', 'race_type': 'Offensive'}]},
        {'name': 'MO-02+IL-12', 'markets': ['St. Louis'],
         'districts': [
             {'state': 'MO', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Wagner', 'race_type': 'Offensive'},
             {'state': 'IL', 'district': '12', 'incumbent_party': 'R', 'incumbent_name': 'Bost', 'race_type': 'Offensive'},
         ]},
        {'name': 'KS-02', 'markets': ['Topeka'],
         'districts': [{'state': 'KS', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Jenkins (open)', 'race_type': 'Offensive'}]},
        {'name': 'AZ-02', 'markets': ['Tucson'],
         'districts': [{'state': 'AZ', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'McSally (open)', 'race_type': 'Offensive'}]},
        {'name': 'VA-07', 'markets': ['Washington'],
         'districts': [{'state': 'VA', 'district': '07', 'incumbent_party': 'R', 'incumbent_name': 'Brat', 'race_type': 'Offensive'}]},
        {'name': 'FL-18', 'markets': ['West Palm Beach'],
         'districts': [{'state': 'FL', 'district': '18', 'incumbent_party': 'R', 'incumbent_name': 'Mast', 'race_type': 'Offensive'}]},
        {'name': 'IL-06+IL-14', 'markets': ['Chicago'],
         'districts': [
             {'state': 'IL', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Roskam', 'race_type': 'Offensive'},
             {'state': 'IL', 'district': '14', 'incumbent_party': 'R', 'incumbent_name': 'Hultgren', 'race_type': 'Offensive'},
         ]},
    ],

    2020: [
        {'name': 'GA-06+GA-07', 'markets': ['Atlanta'],
         'districts': [
             {'state': 'GA', 'district': '06', 'incumbent_party': 'D', 'incumbent_name': 'McBath', 'race_type': 'Defensive'},
             {'state': 'GA', 'district': '07', 'incumbent_party': 'R', 'incumbent_name': 'Woodall (open)', 'race_type': 'Offensive'},
         ]},
        {'name': 'ME-02', 'markets': ['Bangor', 'Portland', 'Presque Isle'],
         'districts': [{'state': 'ME', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Golden', 'race_type': 'Defensive'}]},
        {'name': 'IA-01+IA-02', 'markets': ['Cedar Rapids'],
         'districts': [
             {'state': 'IA', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Finkenauer', 'race_type': 'Defensive'},
             {'state': 'IA', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Loebsack (open)', 'race_type': 'Defensive'},
         ]},
        {'name': 'TX-24', 'markets': ['Dallas-Ft. Worth'],
         'districts': [{'state': 'TX', 'district': '24', 'incumbent_party': 'R', 'incumbent_name': 'Marchant (open)', 'race_type': 'Offensive'}]},
        {'name': 'IA-03', 'markets': ['Des Moines'],
         'districts': [{'state': 'IA', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Axne', 'race_type': 'Defensive'}]},
        {'name': 'MI-08+MI-11', 'markets': ['Detroit'],
         'districts': [
             {'state': 'MI', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Slotkin', 'race_type': 'Defensive'},
             {'state': 'MI', 'district': '11', 'incumbent_party': 'D', 'incumbent_name': 'Stevens', 'race_type': 'Defensive'},
         ]},
        {'name': 'NM-02 (partial via El Paso)', 'markets': ['El Paso'],
         'districts': [{'state': 'NM', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Torres Small', 'race_type': 'Defensive'}]},
        {'name': 'MN-07', 'markets': ['Fargo'],
         'districts': [{'state': 'MN', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Peterson', 'race_type': 'Defensive'}]},
        {'name': 'PA-10', 'markets': ['Harrisburg'],
         'districts': [{'state': 'PA', 'district': '10', 'incumbent_party': 'R', 'incumbent_name': 'Perry', 'race_type': 'Offensive'}]},
        {'name': 'Houston cluster (TX-02/07/22)', 'markets': ['Houston'],
         'districts': [
             {'state': 'TX', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Crenshaw', 'race_type': 'Offensive'},
             {'state': 'TX', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Fletcher', 'race_type': 'Defensive'},
             {'state': 'TX', 'district': '22', 'incumbent_party': 'R', 'incumbent_name': 'Olson (open)', 'race_type': 'Offensive'},
         ]},
        {'name': 'MI-08 (Lansing)', 'markets': ['Lansing'],
         'districts': [{'state': 'MI', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Slotkin', 'race_type': 'Defensive'}]},
        {'name': 'NV-03+NV-04', 'markets': ['Las Vegas'],
         'districts': [
             {'state': 'NV', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Lee', 'race_type': 'Defensive'},
             {'state': 'NV', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'Horsford', 'race_type': 'Defensive'},
         ]},
        {'name': 'MN-01 (Mankato)', 'markets': ['Mankato'],
         'districts': [{'state': 'MN', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Hagedorn', 'race_type': 'Offensive'}]},
        {'name': 'NH cluster (Boston+Manchester)', 'markets': ['Manchester/Boston'],
         'districts': [{'state': 'NH', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Pappas', 'race_type': 'Defensive', 'audit': True, 'notes': 'Reservation pulled — not in FEC.'}]},
        {'name': 'FL-26', 'markets': ['Miami'],
         'districts': [{'state': 'FL', 'district': '26', 'incumbent_party': 'D', 'incumbent_name': 'Mucarsel-Powell', 'race_type': 'Defensive'}]},
        {'name': 'MN-02 (Minneapolis)', 'markets': ['Minneapolis'],
         'districts': [{'state': 'MN', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Craig', 'race_type': 'Defensive', 'audit': True, 'notes': 'Reservation $6.8M vs final $732K — large gap.'}]},
        {'name': 'VA-02', 'markets': ['Norfolk'],
         'districts': [{'state': 'VA', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Luria', 'race_type': 'Defensive'}]},
        {'name': 'NE-02', 'markets': ['Omaha'],
         'districts': [{'state': 'NE', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Bacon', 'race_type': 'Offensive'}]},
        {'name': 'IA-02 (Ottumwa)', 'markets': ['Ottumwa'],
         'districts': [{'state': 'IA', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Loebsack (open)', 'race_type': 'Defensive'}]},
        {'name': 'Philly cluster (PA-01+NJ-02+NJ-03)', 'markets': ['Philadelphia'],
         'districts': [
             {'state': 'PA', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Fitzpatrick', 'race_type': 'Offensive'},
             {'state': 'NJ', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Van Drew', 'race_type': 'Offensive', 'notes': 'Van Drew switched D→R.'},
             {'state': 'NJ', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Kim', 'race_type': 'Defensive'},
         ]},
        {'name': 'AZ-01+AZ-06', 'markets': ['Phoenix'],
         'districts': [
             {'state': 'AZ', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': "O'Halleran", 'race_type': 'Defensive'},
             {'state': 'AZ', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Schweikert', 'race_type': 'Offensive'},
         ]},
        {'name': 'PA-17 (Pittsburgh)', 'markets': ['Pittsburgh'],
         'districts': [{'state': 'PA', 'district': '17', 'incumbent_party': 'D', 'incumbent_name': 'Lamb', 'race_type': 'Defensive', 'audit': True, 'notes': 'Reservation not in FEC — pulled.'}]},
        {'name': 'IA-02+IL-17 (Quad Cities)', 'markets': ['Quad Cities'],
         'districts': [
             {'state': 'IA', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Loebsack (open)', 'race_type': 'Defensive'},
             {'state': 'IL', 'district': '17', 'incumbent_party': 'D', 'incumbent_name': 'Bustos', 'race_type': 'Defensive'},
         ]},
        {'name': 'VA-07', 'markets': ['Richmond'],
         'districts': [{'state': 'VA', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Spanberger', 'race_type': 'Defensive'}]},
        {'name': 'MN-01 (Rochester)', 'markets': ['Rochester'],
         'districts': [{'state': 'MN', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Hagedorn', 'race_type': 'Offensive'}]},
        {'name': 'TX-21+TX-23', 'markets': ['San Antonio'],
         'districts': [
             {'state': 'TX', 'district': '21', 'incumbent_party': 'R', 'incumbent_name': 'Roy', 'race_type': 'Offensive'},
             {'state': 'TX', 'district': '23', 'incumbent_party': 'R', 'incumbent_name': 'Hurd (open)', 'race_type': 'Offensive'},
         ]},
        {'name': 'PA-08', 'markets': ['Wilkes Barre'],
         'districts': [{'state': 'PA', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Cartwright', 'race_type': 'Defensive'}]},
    ],

    2022: [
        {'name': 'GA-02 cluster', 'markets': ['Albany', 'Columbus', 'Macon'],
         'districts': [{'state': 'GA', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Bishop', 'race_type': 'Defensive'}]},
        {'name': 'NM-02+NM-03', 'markets': ['Albuquerque'],
         'districts': [
             {'state': 'NM', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Herrell', 'race_type': 'Offensive'},
             {'state': 'NM', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Leger Fernandez', 'race_type': 'Defensive'},
         ]},
        {'name': 'CA-22 (Bakersfield)', 'markets': ['Bakersfield', 'Bakersfield (Spanish)'],
         'districts': [{'state': 'CA', 'district': '22', 'incumbent_party': 'O', 'incumbent_name': 'new seat (redistrict)', 'race_type': 'Offensive'}]},
        {'name': 'ME-02', 'markets': ['Bangor', 'Portland', 'Presque Isle'],
         'districts': [{'state': 'ME', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Golden', 'race_type': 'Defensive'}]},
        {'name': 'OR-05 (Bend)', 'markets': ['Bend'],
         'districts': [{'state': 'OR', 'district': '05', 'incumbent_party': 'D', 'incumbent_name': 'Schrader (open)', 'race_type': 'Defensive', 'audit': True, 'notes': 'Not in FEC — reservation pulled or moved.'}]},
        {'name': 'NH-01+NH-02', 'markets': ['Boston', 'NH (WMUR)'],
         'districts': [
             {'state': 'NH', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Pappas', 'race_type': 'Defensive'},
             {'state': 'NH', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Kuster', 'race_type': 'Defensive'},
         ]},
        {'name': 'TX-34 cluster', 'markets': ['Corpus Christi', 'Harlingen', 'Harlingen (Spanish)'],
         'districts': [
             {'state': 'TX', 'district': '34', 'incumbent_party': 'D', 'incumbent_name': 'Vela (open)', 'race_type': 'Defensive'},
             {'state': 'TX', 'district': '15', 'incumbent_party': 'D', 'incumbent_name': 'Gonzalez (open, new map)', 'race_type': 'Defensive'},
         ]},
        {'name': 'VA-07 (DC+Charlottesville)', 'markets': ['Washington'],
         'districts': [{'state': 'VA', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Spanberger', 'race_type': 'Defensive'}]},
        {'name': 'CO-07+CO-08', 'markets': ['Denver'],
         'districts': [
             {'state': 'CO', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Perlmutter (open)', 'race_type': 'Defensive'},
             {'state': 'CO', 'district': '08', 'incumbent_party': 'O', 'incumbent_name': 'new seat', 'race_type': 'Offensive'},
         ]},
        {'name': 'IA-03', 'markets': ['Des Moines'],
         'districts': [{'state': 'IA', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Axne', 'race_type': 'Defensive'}]},
        {'name': 'Detroit (unclear)', 'markets': ['Detroit'],
         'districts': [{'state': 'MI', 'district': '10', 'incumbent_party': 'O', 'incumbent_name': 'open/new map', 'race_type': 'Offensive', 'audit': True, 'notes': 'Detroit DMA reservation — no Detroit-DMA district in 2022 FEC.'}]},
        {'name': 'NM-02 (El Paso partial)', 'markets': ['El Paso'],
         'districts': [{'state': 'NM', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Herrell', 'race_type': 'Offensive'}]},
        {'name': 'MI-08 (Flint)', 'markets': ['Flint'],
         'districts': [{'state': 'MI', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Kildee', 'race_type': 'Defensive'}]},
        {'name': 'CA-13+CA-22 (Fresno)', 'markets': ['Fresno', 'Fresno (Spanish)'],
         'districts': [
             {'state': 'CA', 'district': '13', 'incumbent_party': 'O', 'incumbent_name': 'new seat', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '22', 'incumbent_party': 'O', 'incumbent_name': 'Valadao (redistrict)', 'race_type': 'Offensive'},
         ]},
        {'name': 'MI-03 (Grand Rapids)', 'markets': ['Grand Rapids'],
         'districts': [{'state': 'MI', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Meijer (primaried)', 'race_type': 'Offensive'}]},
        {'name': 'KS-03', 'markets': ['Kansas City'],
         'districts': [{'state': 'KS', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Davids', 'race_type': 'Defensive'}]},
        {'name': 'WI-03 (La Crosse)', 'markets': ['La Crosse'],
         'districts': [{'state': 'WI', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Kind (open)', 'race_type': 'Defensive', 'audit': True, 'notes': 'Not in FEC — reservation likely pulled.'}]},
        {'name': 'MI-07 (Lansing)', 'markets': ['Lansing'],
         'districts': [{'state': 'MI', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Slotkin', 'race_type': 'Defensive'}]},
        {'name': 'TX-28 (Laredo)', 'markets': ['Laredo', 'Laredo (Spanish)'],
         'districts': [{'state': 'TX', 'district': '28', 'incumbent_party': 'D', 'incumbent_name': 'Cuellar', 'race_type': 'Defensive'}]},
        {'name': 'NV cluster (NV-01/03/04)', 'markets': ['Las Vegas'],
         'districts': [
             {'state': 'NV', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Titus', 'race_type': 'Defensive'},
             {'state': 'NV', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Lee', 'race_type': 'Defensive'},
             {'state': 'NV', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'Horsford', 'race_type': 'Defensive'},
         ]},
        {'name': 'LA cluster (CA-27/45/47/49)', 'markets': ['Los Angeles'],
         'districts': [
             {'state': 'CA', 'district': '27', 'incumbent_party': 'R', 'incumbent_name': 'Garcia', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '45', 'incumbent_party': 'R', 'incumbent_name': 'Steel', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '47', 'incumbent_party': 'O', 'incumbent_name': 'new seat (Porter)', 'race_type': 'Defensive'},
             {'state': 'CA', 'district': '49', 'incumbent_party': 'D', 'incumbent_name': 'Levin', 'race_type': 'Defensive'},
         ]},
        {'name': 'MN-02', 'markets': ['Minneapolis'],
         'districts': [{'state': 'MN', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Craig', 'race_type': 'Defensive'}]},
        {'name': 'VA-02', 'markets': ['Norfolk'],
         'districts': [{'state': 'VA', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Luria', 'race_type': 'Defensive'}]},
        {'name': 'NE-02', 'markets': ['Omaha'],
         'districts': [{'state': 'NE', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Bacon', 'race_type': 'Offensive'}]},
        {'name': 'IL-17 (Peoria)', 'markets': ['Peoria'],
         'districts': [{'state': 'IL', 'district': '17', 'incumbent_party': 'D', 'incumbent_name': 'Bustos (open)', 'race_type': 'Defensive'}]},
        {'name': 'PA-07 (Philadelphia)', 'markets': ['Philadelphia'],
         'districts': [{'state': 'PA', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Wild', 'race_type': 'Defensive'}]},
        {'name': 'AZ cluster (AZ-01/04/06)', 'markets': ['Phoenix'],
         'districts': [
             {'state': 'AZ', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Schweikert', 'race_type': 'Offensive'},
             {'state': 'AZ', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'Stanton', 'race_type': 'Defensive'},
             {'state': 'AZ', 'district': '06', 'incumbent_party': 'O', 'incumbent_name': 'new seat', 'race_type': 'Offensive'},
         ]},
        {'name': 'PA-17 (Pittsburgh)', 'markets': ['Pittsburgh'],
         'districts': [{'state': 'PA', 'district': '17', 'incumbent_party': 'D', 'incumbent_name': 'Lamb (open)', 'race_type': 'Defensive'}]},
        {'name': 'OR-06 (Portland)', 'markets': ['Portland'],
         'districts': [{'state': 'OR', 'district': '06', 'incumbent_party': 'O', 'incumbent_name': 'new seat', 'race_type': 'Offensive'}]},
        {'name': 'QC (IA-01+IL-17)', 'markets': ['Quad Cities'],
         'districts': [
             {'state': 'IA', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Miller-Meeks', 'race_type': 'Offensive'},
             {'state': 'IL', 'district': '17', 'incumbent_party': 'D', 'incumbent_name': 'Bustos (open)', 'race_type': 'Defensive'},
         ]},
        {'name': 'NC-01+NC-13 (Raleigh)', 'markets': ['Raleigh'],
         'districts': [
             {'state': 'NC', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Butterfield (open)', 'race_type': 'Defensive'},
             {'state': 'NC', 'district': '13', 'incumbent_party': 'O', 'incumbent_name': 'new seat (redistrict)', 'race_type': 'Offensive'},
         ]},
        {'name': 'IL-14 (Rockford)', 'markets': ['Rockford'],
         'districts': [{'state': 'IL', 'district': '14', 'incumbent_party': 'D', 'incumbent_name': 'Underwood', 'race_type': 'Defensive'}]},
        {'name': 'CA-09+CA-13 (Sacramento)', 'markets': ['Sacramento'],
         'districts': [
             {'state': 'CA', 'district': '09', 'incumbent_party': 'D', 'incumbent_name': 'McNerney (open)', 'race_type': 'Defensive'},
             {'state': 'CA', 'district': '13', 'incumbent_party': 'O', 'incumbent_name': 'new seat', 'race_type': 'Offensive'},
         ]},
        {'name': 'TX-28 (San Antonio)', 'markets': ['San Antonio', 'San Antonio (Spanish)'],
         'districts': [{'state': 'TX', 'district': '28', 'incumbent_party': 'D', 'incumbent_name': 'Cuellar', 'race_type': 'Defensive'}]},
        {'name': 'CA-49 (San Diego)', 'markets': ['San Diego'],
         'districts': [{'state': 'CA', 'district': '49', 'incumbent_party': 'D', 'incumbent_name': 'Levin', 'race_type': 'Defensive'}]},
        {'name': 'WA-08 (Seattle)', 'markets': ['Seattle'],
         'districts': [{'state': 'WA', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Schrier', 'race_type': 'Defensive'}]},
        {'name': 'AZ-06 (Tucson)', 'markets': ['Tucson'],
         'districts': [{'state': 'AZ', 'district': '06', 'incumbent_party': 'O', 'incumbent_name': 'new seat', 'race_type': 'Offensive'}]},
        {'name': 'WI-03 (Wausau)', 'markets': ['Wausau'],
         'districts': [{'state': 'WI', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Kind (open)', 'race_type': 'Defensive', 'audit': True, 'notes': 'Not in FEC.'}]},
        {'name': 'PA-08 (Wilkes Barre)', 'markets': ['Wilkes Barre'],
         'districts': [{'state': 'PA', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Cartwright', 'race_type': 'Defensive'}]},
    ],

    2024: [
        {'name': 'NY-19 cluster (Albany+Binghamton)', 'markets': ['Albany', 'Binghamton'],
         'districts': [{'state': 'NY', 'district': '19', 'incumbent_party': 'R', 'incumbent_name': 'Molinaro', 'race_type': 'Offensive'}]},
        {'name': 'NM-02 cluster', 'markets': ['Albuquerque', 'Albuquerque (Spanish)', 'El Paso', 'El Paso (Spanish)', 'Las Cruces'],
         'districts': [{'state': 'NM', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Vasquez', 'race_type': 'Defensive'}]},
        {'name': 'CA-22 (Bakersfield)', 'markets': ['Bakersfield', 'Bakersfield (Spanish)'],
         'districts': [{'state': 'CA', 'district': '22', 'incumbent_party': 'R', 'incumbent_name': 'Valadao', 'race_type': 'Offensive'}]},
        {'name': 'ME-02', 'markets': ['Bangor', 'Portland', 'Presque Isle'],
         'districts': [{'state': 'ME', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Golden', 'race_type': 'Defensive'}]},
        {'name': 'OR-05 cluster (Bend+Portland)', 'markets': ['Bend', 'Portland OR'],
         'districts': [
             {'state': 'OR', 'district': '05', 'incumbent_party': 'R', 'incumbent_name': 'Chavez-DeRemer', 'race_type': 'Offensive'},
             {'state': 'WA', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Gluesenkamp Perez', 'race_type': 'Defensive', 'notes': 'WA-03 in Portland OR DMA.'},
         ]},
        {'name': 'NH cluster (Boston+Manchester)', 'markets': ['Boston', 'Manchester'],
         'districts': [{'state': 'NH', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Kuster (open)', 'race_type': 'Defensive', 'audit': True, 'notes': 'No NH seat in 2024 FEC — pulled or moved.'}]},
        {'name': 'VT/NY North (Burlington)', 'markets': ['Burlington'],
         'districts': [{'state': 'VT', 'district': 'AL', 'incumbent_party': 'D', 'incumbent_name': 'Balint', 'race_type': 'Defensive', 'audit': True, 'notes': 'Unclear target — not in FEC.'}]},
        {'name': 'MT-01 cluster', 'markets': ['Butte-Bozeman', 'Missoula'],
         'districts': [{'state': 'MT', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Zinke', 'race_type': 'Offensive'}]},
        {'name': 'OH-01 (Cincinnati)', 'markets': ['Cincinnati'],
         'districts': [{'state': 'OH', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Landsman', 'race_type': 'Defensive', 'audit': True, 'notes': 'Not in FEC — pulled or moved.'}]},
        {'name': 'OH-13 (Cleveland)', 'markets': ['Cleveland'],
         'districts': [{'state': 'OH', 'district': '13', 'incumbent_party': 'D', 'incumbent_name': 'Sykes', 'race_type': 'Defensive'}]},
        {'name': 'TX-34 (Corpus Christi)', 'markets': ['Corpus Christi'],
         'districts': [{'state': 'TX', 'district': '34', 'incumbent_party': 'D', 'incumbent_name': 'Gonzalez', 'race_type': 'Defensive'}]},
        {'name': 'CO-08 (Denver)', 'markets': ['Denver'],
         'districts': [{'state': 'CO', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Caraveo', 'race_type': 'Defensive'}]},
        {'name': 'IA-03 (Des Moines)', 'markets': ['Des Moines'],
         'districts': [{'state': 'IA', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Nunn', 'race_type': 'Offensive'}]},
        {'name': 'MI-10 (Detroit)', 'markets': ['Detroit'],
         'districts': [{'state': 'MI', 'district': '10', 'incumbent_party': 'R', 'incumbent_name': 'James', 'race_type': 'Offensive'}]},
        {'name': 'MI-08 (Flint)', 'markets': ['Flint'],
         'districts': [{'state': 'MI', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Kildee (open)', 'race_type': 'Defensive'}]},
        {'name': 'CA-13+CA-22 (Fresno)', 'markets': ['Fresno', 'Fresno (Spanish)'],
         'districts': [
             {'state': 'CA', 'district': '13', 'incumbent_party': 'R', 'incumbent_name': 'Duarte', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '22', 'incumbent_party': 'R', 'incumbent_name': 'Valadao', 'race_type': 'Offensive'},
         ]},
        {'name': 'MI-03 (Grand Rapids)', 'markets': ['Grand Rapids'],
         'districts': [{'state': 'MI', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Scholten', 'race_type': 'Defensive'}]},
        {'name': 'NC-01 cluster (Greenville+Raleigh)', 'markets': ['Greenville', 'Raleigh'],
         'districts': [{'state': 'NC', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Davis', 'race_type': 'Defensive'}]},
        {'name': 'TX-15+TX-34 (Harlingen)', 'markets': ['Harlingen', 'Harlingen (Spanish)'],
         'districts': [
             {'state': 'TX', 'district': '15', 'incumbent_party': 'R', 'incumbent_name': 'De La Cruz', 'race_type': 'Offensive'},
             {'state': 'TX', 'district': '34', 'incumbent_party': 'D', 'incumbent_name': 'Gonzalez', 'race_type': 'Defensive'},
         ]},
        {'name': 'PA-10 (Harrisburg)', 'markets': ['Harrisburg'],
         'districts': [{'state': 'PA', 'district': '10', 'incumbent_party': 'R', 'incumbent_name': 'Perry', 'race_type': 'Offensive'}]},
        {'name': 'CT-05 (Hartford)', 'markets': ['Hartford'],
         'districts': [{'state': 'CT', 'district': '05', 'incumbent_party': 'D', 'incumbent_name': 'Hayes', 'race_type': 'Defensive'}]},
        {'name': 'KS-03 (KC)', 'markets': ['Kansas City'],
         'districts': [{'state': 'KS', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Davids', 'race_type': 'Defensive'}]},
        {'name': 'MI-07 (Lansing)', 'markets': ['Lansing'],
         'districts': [{'state': 'MI', 'district': '07', 'incumbent_party': 'O', 'incumbent_name': 'Slotkin (open, ran for Sen)', 'race_type': 'Defensive'}]},
        {'name': 'NV cluster (NV-03+other)', 'markets': ['Las Vegas', 'Las Vegas (Spanish)'],
         'districts': [{'state': 'NV', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Lee', 'race_type': 'Defensive', 'audit': True, 'notes': 'Big reservation ($6.8M) vs tiny final ($214K) — most NV spend pulled.'}]},
        {'name': 'LA cluster (CA-27/41/45/47/49)', 'markets': ['Los Angeles', 'Los Angeles (Spanish)'],
         'districts': [
             {'state': 'CA', 'district': '27', 'incumbent_party': 'R', 'incumbent_name': 'Garcia', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '41', 'incumbent_party': 'R', 'incumbent_name': 'Calvert', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '45', 'incumbent_party': 'R', 'incumbent_name': 'Steel', 'race_type': 'Offensive'},
             {'state': 'CA', 'district': '47', 'incumbent_party': 'D', 'incumbent_name': 'Porter (open)', 'race_type': 'Defensive'},
             {'state': 'CA', 'district': '49', 'incumbent_party': 'D', 'incumbent_name': 'Levin', 'race_type': 'Defensive'},
         ]},
        {'name': 'VA-02 (Norfolk)', 'markets': ['Norfolk'],
         'districts': [{'state': 'VA', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Kiggans', 'race_type': 'Offensive'}]},
        {'name': 'NYC cluster (NY-03/04/17/18, NJ-07)', 'markets': ['New York'],
         'districts': [
             {'state': 'NY', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Suozzi (returned mid-cycle)', 'race_type': 'Defensive'},
             {'state': 'NY', 'district': '04', 'incumbent_party': 'R', 'incumbent_name': "D'Esposito", 'race_type': 'Offensive'},
             {'state': 'NY', 'district': '17', 'incumbent_party': 'R', 'incumbent_name': 'Lawler', 'race_type': 'Offensive'},
             {'state': 'NY', 'district': '18', 'incumbent_party': 'D', 'incumbent_name': 'Ryan', 'race_type': 'Defensive'},
             {'state': 'NJ', 'district': '07', 'incumbent_party': 'R', 'incumbent_name': 'Kean Jr.', 'race_type': 'Offensive'},
         ]},
        {'name': 'NE-02 (Omaha)', 'markets': ['Omaha'],
         'districts': [{'state': 'NE', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Bacon', 'race_type': 'Offensive'}]},
        {'name': 'CA-41 (Palm Springs, subset of LA cluster)', 'markets': ['Palm Springs'],
         'districts': [{'state': 'CA', 'district': '41', 'incumbent_party': 'R', 'incumbent_name': 'Calvert', 'race_type': 'Offensive'}]},
        {'name': 'PA-07 (Philadelphia)', 'markets': ['Philadelphia'],
         'districts': [{'state': 'PA', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Wild', 'race_type': 'Defensive'}]},
        {'name': 'AZ-01 (Phoenix)', 'markets': ['Phoenix'],
         'districts': [{'state': 'AZ', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Schweikert', 'race_type': 'Offensive'}]},
        {'name': 'PA-17 (Pittsburgh)', 'markets': ['Pittsburgh'],
         'districts': [{'state': 'PA', 'district': '17', 'incumbent_party': 'D', 'incumbent_name': 'Deluzio', 'race_type': 'Defensive'}]},
        {'name': 'CA-13 (Sacramento)', 'markets': ['Sacramento', 'Sacramento (Spanish)'],
         'districts': [{'state': 'CA', 'district': '13', 'incumbent_party': 'R', 'incumbent_name': 'Duarte', 'race_type': 'Offensive'}]},
        {'name': 'TX unclear (San Antonio)', 'markets': ['San Antonio'],
         'districts': [{'state': 'TX', 'district': '28', 'incumbent_party': 'D', 'incumbent_name': 'Cuellar', 'race_type': 'Defensive', 'audit': True, 'notes': 'Not in 2024 FEC — reservation pulled.'}]},
        {'name': 'NY-22 cluster (Syracuse+Utica)', 'markets': ['Syracuse', 'Utica'],
         'districts': [{'state': 'NY', 'district': '22', 'incumbent_party': 'R', 'incumbent_name': 'Williams', 'race_type': 'Offensive'}]},
        {'name': 'OH-09 (Toledo)', 'markets': ['Toledo'],
         'districts': [{'state': 'OH', 'district': '09', 'incumbent_party': 'D', 'incumbent_name': 'Kaptur', 'race_type': 'Defensive'}]},
        {'name': 'AZ-06 (Tucson)', 'markets': ['Tucson'],
         'districts': [{'state': 'AZ', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Ciscomani', 'race_type': 'Offensive'}]},
        {'name': 'VA-07 (DC+Charlottesville)', 'markets': ['Washington', 'Charlottesville'],
         'districts': [{'state': 'VA', 'district': '07', 'incumbent_party': 'O', 'incumbent_name': 'Spanberger (open, ran for Gov)', 'race_type': 'Defensive'}]},
        {'name': 'PA-08 (Wilkes Barre)', 'markets': ['Wilkes Barre'],
         'districts': [{'state': 'PA', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Cartwright', 'race_type': 'Defensive'}]},
    ],
}


# Un-reserved DMA groups: districts HMP spent on but with no spring reservation
# market. Grouped by DMA so the R² analysis treats reserved and un-reserved sides
# at the same granularity.
UNRES_GROUPS = {
    2018: [
        {'name': 'UNRES Syracuse-Utica', 'markets': [], 'districts': [
            {'state': 'NY', 'district': '22', 'incumbent_party': 'R', 'incumbent_name': 'Tenney', 'race_type': 'Offensive'},
            {'state': 'NY', 'district': '24', 'incumbent_party': 'R', 'incumbent_name': 'Katko', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Champaign-Springfield', 'markets': [], 'districts': [
            {'state': 'IL', 'district': '13', 'incumbent_party': 'R', 'incumbent_name': 'Davis', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Rochester-Mason City', 'markets': [], 'districts': [
            {'state': 'MN', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Walz (open)', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Cincinnati', 'markets': [], 'districts': [
            {'state': 'OH', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Chabot', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Greensboro', 'markets': [], 'districts': [
            {'state': 'NC', 'district': '13', 'incumbent_party': 'R', 'incumbent_name': 'Budd', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Atlanta', 'markets': [], 'districts': [
            {'state': 'GA', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Handel', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Norfolk', 'markets': [], 'districts': [
            {'state': 'VA', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Taylor', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Duluth', 'markets': [], 'districts': [
            {'state': 'MN', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Nolan (open)', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Charlotte', 'markets': [], 'districts': [
            {'state': 'NC', 'district': '09', 'incumbent_party': 'R', 'incumbent_name': 'Pittenger (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Green Bay-Milwaukee', 'markets': [], 'districts': [
            {'state': 'WI', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Grothman', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Fresno-Bakersfield', 'markets': [], 'districts': [
            {'state': 'CA', 'district': '21', 'incumbent_party': 'R', 'incumbent_name': 'Valadao', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Fargo', 'markets': [], 'districts': [
            {'state': 'ND', 'district': '00', 'incumbent_party': 'R', 'incumbent_name': 'Cramer (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Little Rock', 'markets': [], 'districts': [
            {'state': 'AR', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Hill', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Austin', 'markets': [], 'districts': [
            {'state': 'TX', 'district': '21', 'incumbent_party': 'R', 'incumbent_name': 'Smith (open)', 'race_type': 'Offensive'},
            {'state': 'TX', 'district': '31', 'incumbent_party': 'R', 'incumbent_name': 'Carter', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Cleveland', 'markets': [], 'districts': [
            {'state': 'OH', 'district': '07', 'incumbent_party': 'R', 'incumbent_name': 'Gibbs', 'race_type': 'Offensive'},
            {'state': 'OH', 'district': '14', 'incumbent_party': 'R', 'incumbent_name': 'Joyce', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Columbus', 'markets': [], 'districts': [
            {'state': 'OH', 'district': '12', 'incumbent_party': 'R', 'incumbent_name': 'Tiberi (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Harrisburg', 'markets': [], 'districts': [
            {'state': 'PA', 'district': '10', 'incumbent_party': 'R', 'incumbent_name': 'Perry', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Louisville', 'markets': [], 'districts': [
            {'state': 'IN', 'district': '09', 'incumbent_party': 'R', 'incumbent_name': 'Hollingsworth', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Tampa', 'markets': [], 'districts': [
            {'state': 'FL', 'district': '16', 'incumbent_party': 'R', 'incumbent_name': 'Buchanan', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Albuquerque', 'markets': [], 'districts': [
            {'state': 'NM', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Pearce (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Erie', 'markets': [], 'districts': [
            {'state': 'PA', 'district': '16', 'incumbent_party': 'R', 'incumbent_name': 'Kelly', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES South Bend', 'markets': [], 'districts': [
            {'state': 'IN', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Walorski', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Portland OR', 'markets': [], 'districts': [
            {'state': 'WA', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Herrera Beutler', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Montana', 'markets': [], 'districts': [
            {'state': 'MT', 'district': '00', 'incumbent_party': 'R', 'incumbent_name': 'Gianforte', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Pittsburgh', 'markets': [], 'districts': [
            {'state': 'PA', 'district': '17', 'incumbent_party': 'R', 'incumbent_name': 'Rothfus', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Philadelphia (NJ-02)', 'markets': [], 'districts': [
            {'state': 'NJ', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'LoBiondo (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Charlottesville', 'markets': [], 'districts': [
            {'state': 'VA', 'district': '05', 'incumbent_party': 'R', 'incumbent_name': 'Garrett (open)', 'race_type': 'Offensive'},
        ]},
    ],

    2020: [
        # NYC DMA cluster — 5 un-reserved districts
        {'name': 'UNRES NYC cluster', 'markets': [], 'districts': [
            {'state': 'NY', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Zeldin', 'race_type': 'Offensive'},
            {'state': 'NY', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'King (open)', 'race_type': 'Offensive'},
            {'state': 'NY', 'district': '11', 'incumbent_party': 'D', 'incumbent_name': 'Rose', 'race_type': 'Defensive'},
            {'state': 'NJ', 'district': '05', 'incumbent_party': 'D', 'incumbent_name': 'Gottheimer', 'race_type': 'Defensive'},
            {'state': 'NJ', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Malinowski', 'race_type': 'Defensive'},
        ]},
        # LA DMA cluster — 3 un-reserved districts
        {'name': 'UNRES LA cluster', 'markets': [], 'districts': [
            {'state': 'CA', 'district': '25', 'incumbent_party': 'R', 'incumbent_name': 'Garcia (special)', 'race_type': 'Offensive'},
            {'state': 'CA', 'district': '39', 'incumbent_party': 'D', 'incumbent_name': 'Cisneros', 'race_type': 'Defensive'},
            {'state': 'CA', 'district': '48', 'incumbent_party': 'D', 'incumbent_name': 'Rouda', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Salt Lake City', 'markets': [], 'districts': [
            {'state': 'UT', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'McAdams', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Syracuse-Utica', 'markets': [], 'districts': [
            {'state': 'NY', 'district': '22', 'incumbent_party': 'D', 'incumbent_name': 'Brindisi', 'race_type': 'Defensive'},
            {'state': 'NY', 'district': '24', 'incumbent_party': 'R', 'incumbent_name': 'Katko', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Fresno-Bakersfield', 'markets': [], 'districts': [
            {'state': 'CA', 'district': '21', 'incumbent_party': 'D', 'incumbent_name': 'Cox', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Indianapolis', 'markets': [], 'districts': [
            {'state': 'IN', 'district': '05', 'incumbent_party': 'R', 'incumbent_name': 'Brooks (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Champaign-Springfield', 'markets': [], 'districts': [
            {'state': 'IL', 'district': '13', 'incumbent_party': 'R', 'incumbent_name': 'Davis', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Cincinnati', 'markets': [], 'districts': [
            {'state': 'OH', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Chabot', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Grand Rapids', 'markets': [], 'districts': [
            {'state': 'MI', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Amash (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Kalamazoo', 'markets': [], 'districts': [
            {'state': 'MI', 'district': '06', 'incumbent_party': 'R', 'incumbent_name': 'Upton', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Oklahoma City', 'markets': [], 'districts': [
            {'state': 'OK', 'district': '05', 'incumbent_party': 'D', 'incumbent_name': 'Horn', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Charleston', 'markets': [], 'districts': [
            {'state': 'SC', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Cunningham', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Charlottesville', 'markets': [], 'districts': [
            {'state': 'VA', 'district': '05', 'incumbent_party': 'R', 'incumbent_name': 'Riggleman (primaried)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES St. Louis', 'markets': [], 'districts': [
            {'state': 'MO', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Wagner', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Eugene-Medford', 'markets': [], 'districts': [
            {'state': 'OR', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'DeFazio', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Grand Junction', 'markets': [], 'districts': [
            {'state': 'CO', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Tipton (primaried)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Montana', 'markets': [], 'districts': [
            {'state': 'MT', 'district': '00', 'incumbent_party': 'R', 'incumbent_name': 'Gianforte (open)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Little Rock', 'markets': [], 'districts': [
            {'state': 'AR', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Hill', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Anchorage', 'markets': [], 'districts': [
            {'state': 'AK', 'district': '00', 'incumbent_party': 'R', 'incumbent_name': 'Young', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Chicago', 'markets': [], 'districts': [
            {'state': 'IL', 'district': '14', 'incumbent_party': 'D', 'incumbent_name': 'Underwood', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES La Crosse', 'markets': [], 'districts': [
            {'state': 'WI', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Kind', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Charlotte', 'markets': [], 'districts': [
            {'state': 'NC', 'district': '08', 'incumbent_party': 'R', 'incumbent_name': 'Hudson', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Sacramento', 'markets': [], 'districts': [
            {'state': 'CA', 'district': '04', 'incumbent_party': 'R', 'incumbent_name': 'McClintock', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Tampa', 'markets': [], 'districts': [
            {'state': 'FL', 'district': '15', 'incumbent_party': 'R', 'incumbent_name': 'Spano', 'race_type': 'Offensive'},
            {'state': 'FL', 'district': '16', 'incumbent_party': 'R', 'incumbent_name': 'Buchanan', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Kansas City', 'markets': [], 'districts': [
            {'state': 'KS', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Davids', 'race_type': 'Defensive'},
        ]},
    ],

    2022: [
        # NYC DMA cluster
        {'name': 'UNRES NYC cluster', 'markets': [], 'districts': [
            {'state': 'NJ', 'district': '05', 'incumbent_party': 'D', 'incumbent_name': 'Gottheimer', 'race_type': 'Defensive'},
            {'state': 'NJ', 'district': '07', 'incumbent_party': 'D', 'incumbent_name': 'Malinowski', 'race_type': 'Defensive'},
            {'state': 'NJ', 'district': '11', 'incumbent_party': 'D', 'incumbent_name': 'Sherrill', 'race_type': 'Defensive'},
            {'state': 'NY', 'district': '02', 'incumbent_party': 'R', 'incumbent_name': 'Garbarino', 'race_type': 'Offensive'},
            {'state': 'NY', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Suozzi (open)', 'race_type': 'Defensive'},
            {'state': 'NY', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'Rice (open)', 'race_type': 'Defensive'},
            {'state': 'NY', 'district': '18', 'incumbent_party': 'D', 'incumbent_name': 'Ryan', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Philadelphia (NJ-03)', 'markets': [], 'districts': [
            {'state': 'NJ', 'district': '03', 'incumbent_party': 'D', 'incumbent_name': 'Kim', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Chicago', 'markets': [], 'districts': [
            {'state': 'IN', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Mrvan', 'race_type': 'Defensive'},
            {'state': 'IL', 'district': '06', 'incumbent_party': 'D', 'incumbent_name': 'Casten', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Albany', 'markets': [], 'districts': [
            {'state': 'NY', 'district': '19', 'incumbent_party': 'D', 'incumbent_name': 'Delgado (open)', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Syracuse', 'markets': [], 'districts': [
            {'state': 'NY', 'district': '22', 'incumbent_party': 'O', 'incumbent_name': 'new seat (redistrict)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Rochester NY', 'markets': [], 'districts': [
            {'state': 'NY', 'district': '25', 'incumbent_party': 'D', 'incumbent_name': 'Morelle', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Hartford', 'markets': [], 'districts': [
            {'state': 'CT', 'district': '05', 'incumbent_party': 'D', 'incumbent_name': 'Hayes', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Providence', 'markets': [], 'districts': [
            {'state': 'RI', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Langevin (open)', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Cleveland', 'markets': [], 'districts': [
            {'state': 'OH', 'district': '13', 'incumbent_party': 'O', 'incumbent_name': 'new seat', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Cincinnati', 'markets': [], 'districts': [
            {'state': 'OH', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Chabot', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Toledo', 'markets': [], 'districts': [
            {'state': 'OH', 'district': '09', 'incumbent_party': 'D', 'incumbent_name': 'Kaptur', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Champaign-Springfield', 'markets': [], 'districts': [
            {'state': 'IL', 'district': '13', 'incumbent_party': 'O', 'incumbent_name': 'new seat (redistrict)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Flagstaff', 'markets': [], 'districts': [
            {'state': 'AZ', 'district': '02', 'incumbent_party': 'O', 'incumbent_name': 'new seat (redistrict)', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Eugene-Medford', 'markets': [], 'districts': [
            {'state': 'OR', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'DeFazio (open)', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Portland OR', 'markets': [], 'districts': [
            {'state': 'WA', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Herrera Beutler (primaried)', 'race_type': 'Offensive'},
        ]},
    ],

    2024: [
        {'name': 'UNRES Cedar Rapids-Quad Cities', 'markets': [], 'districts': [
            {'state': 'IA', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Miller-Meeks', 'race_type': 'Offensive'},
            {'state': 'IL', 'district': '17', 'incumbent_party': 'D', 'incumbent_name': 'Sorensen', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Montana', 'markets': [], 'districts': [
            {'state': 'MT', 'district': '00', 'incumbent_party': 'R', 'incumbent_name': 'Zinke', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES La Crosse', 'markets': [], 'districts': [
            {'state': 'WI', 'district': '03', 'incumbent_party': 'R', 'incumbent_name': 'Van Orden', 'race_type': 'Offensive'},
        ]},
        {'name': 'UNRES Minneapolis', 'markets': [], 'districts': [
            {'state': 'MN', 'district': '02', 'incumbent_party': 'D', 'incumbent_name': 'Craig', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Seattle', 'markets': [], 'districts': [
            {'state': 'WA', 'district': '08', 'incumbent_party': 'D', 'incumbent_name': 'Schrier', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Eugene-Medford', 'markets': [], 'districts': [
            {'state': 'OR', 'district': '04', 'incumbent_party': 'D', 'incumbent_name': 'Hoyle', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Chicago', 'markets': [], 'districts': [
            {'state': 'IN', 'district': '01', 'incumbent_party': 'D', 'incumbent_name': 'Mrvan', 'race_type': 'Defensive'},
        ]},
        {'name': 'UNRES Milwaukee', 'markets': [], 'districts': [
            {'state': 'WI', 'district': '01', 'incumbent_party': 'R', 'incumbent_name': 'Steil', 'race_type': 'Offensive'},
        ]},
    ],
}


def all_groups(cycle):
    """Return both reserved and un-reserved groups for a cycle."""
    return GROUPS[cycle] + UNRES_GROUPS.get(cycle, [])


def market_to_group_index(cycle):
    """Return dict: market_name -> group object for the given cycle."""
    idx = {}
    for g in GROUPS[cycle]:
        for m in g['markets']:
            idx[m.lower().strip()] = g
    return idx


def district_to_group_index(cycle):
    """Return dict: (state, district) -> list of groups that contain this district.
    Includes both reserved and un-reserved groups."""
    idx = {}
    for g in all_groups(cycle):
        for d in g['districts']:
            key = (d['state'], d['district'])
            idx.setdefault(key, []).append(g)
    return idx
