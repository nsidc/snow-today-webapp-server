# v0.24.0 (2026-12-03)

* Added support for historic COG files to be accessed for an interactive map
* Added support for ingesting historic plot data

# v0.23.0 (2026-09-24)

* Added support for a "percent of maximum SWE" in the swe.json file
* Modified the swe.json and colorbar images to show cm instead of inches for the swe and
  swe_delta fields.  (NOTE: The values were always in CM, just that the labels were
  incorrect)

# v0.22.0 (2026-08-12)

* Minor changes to update dev docker compose file to not use static mounts for variables and
  colormap files.

# v0.21.4 (2026-05-18)

* Remove plot legend for days without observation.

# v0.21.3 (2026-04-28)

* Add days without observation to variables.json and add grayscale colormap to colormaps.json

# v0.21.2 (2026-01-20)

* Change snow cover units to "sq km"

# v0.21.1 (2024-03-18)

* Add a field `unit` to the SweVariable type
* Add these units to the static SWE variables

# v0.21.0 (2024-03-12)

* Update some variable text for sensors, platforms, and algorithms


# v0.20.0 (2024-03-06)

* Support new SWE column: `percentPeakSWE`.


# v0.19.1 (2024-03-06)

* Fix ingest code to put legends in the location mandated by the specification.


# v0.19.0 (2024-03-05)

* Set `Cache-Control: max-age=900` header in NGINX server
* Add `legendRelativePath` to `snow-surface-properties/regions/root.json` at the
  variable level.
* Update some variable-level labels, names, other text.


# v0.18.0 (2024-03-04)

* Change `historicStartWaterYear` -> `historicWaterYearRange`, a tuple including end
  year.
* SSP: `regions/root.json` migrate variables from region level to region-variable level:
    * `lastDateWithData`
    * `historicWaterYearRange`
		* `historicSource`
    * `waterYear`
    * `waterYearStartDate`


# v0.17.2 (2024-02-22)

* Only 1 variable in the configuration file should have the raster_notprocessed attribute.


# v0.17.1 (2024-02-20)

* Change of variable ids.


# v0.17.0 (2024-02-08)

* Overhaul and document interfaces with Snow Surface Properties and Snow Water
  Equivalent providers.


# v0.16.0 (2022-12-13)

* Tweak text for Normalized SWE legend and longname


# v0.15.0 (2022-12-07)

* Change SWE delta longname and legend text


# v0.14.0 (2022-12-07)

* Add SWE variables to `variables.json` and redefined the `type` attribute for all
  entries
* Generate static SWE legends
* Change `notprocessed` colormap to yellow to match other graphics


# v0.13.1 (2022-12-01)

* Bugfix: Add `./data` directory to ingest docker image


# v0.13.0 (2022-11-29)

* Migrate existing daily ingest task to `ingest-daily-ssp`
* Add `ingest-daily-swe` command to create Snow-Water Equivalent JSON files from
  incoming CSV.


# v0.12.0 (2022-09-20)

* Add `make-dynamic-legends-daily` ops command: Generates legends which have dynamic
  colormap value ranges specified by variable name `$DOWY` in config.


# v0.11.2 (2022-09-17)

* Fixup docker-compose configuration to pass needed environment variables


# v0.11.1 (2022-09-16)

* Fixup deploy and CLI script to not clobber images or leave ended ingest containers
  behind.


# v0.11.0 (2022-09-16)

* Initial release of versioned ingest code and Docker image.


# v0.10.1 (2022-09-15)

* Fix configured precision for Snow Cover Days variable


# v0.10.0 (2022-09-15)

* Add variable parameters to `variables.json`:
  * `precision`: Number of digits to the right of decimal point
  * `longname_plot`: The alternate variable longname displayed for plots


# v0.9.0 (2022-09-15)

* Calculate legend "extend" parameter dynamically based on `value_range` in
  `variables.json`.
* Generate SVGs in a more deterministic manner to minimize superfluous differences.


# v0.8.0 (2022-09-14)

* Recreate legends as SVG
* Update legend appearance to be smaller overall (including font)


# v0.7.1 (2022-09-13)

* Fixup legend labels


# v0.7.0 (2022-09-13)

* Add legends images and update `variables.json` with paths to legends


# v0.6.0 (2022-09-12)

* Solidify the variable `type` field as `enum: ["variable", "notprocessed"]`


# v0.5.0 (2022-09-12)

* Update albedo NODATA value -> 255


# v0.4.1 (2022-09-12)

* Move `notprocessed` var to end of variables index.


# v0.4.0 (2022-09-06)

* Support "default" and "enabled" parameters for variables.


# v0.3.0 (2022-08-24)

* Support a 1-level region hierarchy. Each region can have many sub-region collections,
  each containing many sub-regions.


# v0.2.1 (2022-08-22)

* Fix deploy script docker-compose invocation


# v0.2.0 (2022-08-22)

* Add "US West complete" region


# v0.1.2 (2022-08-22)

* Fixup deployment script typo


# v0.1.1 (2022-08-19)

* Add deployment script


# v0.1.0 (2022-08-18)

* Initial version
