# Clone the dataset (metadata only)
datalad clone https://github.com/nemarDatasets/nm000304.git

# Navigate into the dataset
cd nm000304

# Download every EDF file in the dataset, including subdirectories
datalad get '**/*.edf'