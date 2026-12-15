require_relative "lib/crawlora/crunchyroll/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-crunchyroll"
  spec.version = Crawlora::Crunchyroll::VERSION
  spec.summary = "Crunchyroll API client for Crawlora (30 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Crunchyroll API. Access anime discovery, series, seasons and episodes, release schedules, and music videos. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-crunchyroll", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-crunchyroll/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
