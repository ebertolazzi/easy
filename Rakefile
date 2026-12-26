# frozen_string_literal: true

#
# EASY macros: build the PDF manuals, run the regression tests and build the
# online documentation (Sphinx, in doc_generate/; see doc_generate/README-DOC.md).
#
#   rake pdf          PDF manuals, easy_doc/<package>/doc*.pdf (latexmk)
#   rake test         regression tests in tests/ (ENGINE=lualatex to change engine)
#   rake examples     typeset the examples of the manuals as SVG for the web site
#   rake doc          web site in doc_generate/build/html
#   rake doc_install  web site copied into docs/ (published by GitHub Pages)
#   rake doc_clean    remove the generated files of the web site
#   rake ctan         CTAN upload archive build_ctan/easy.zip (ctan/SUBMISSION.md)
#   rake clean        remove the LaTeX auxiliary files
#

%w[colorize fileutils].each do |lib|
  begin
    require lib
  rescue LoadError
    warn "Install the #{lib} gem:\n $ (sudo) gem install #{lib}"
    exit 1
  end
end

require 'rake/clean'
require 'shellwords'

PROJECT_ROOT  = File.expand_path(__dir__)
TEX_DIR       = File.join(PROJECT_ROOT, 'tex')
MANUAL_DIR    = File.join(PROJECT_ROOT, 'easy_doc')
TESTS_DIR     = File.join(PROJECT_ROOT, 'tests')
DOC_DIR       = File.join(PROJECT_ROOT, 'doc_generate')
DOC_BUILD_DIR = File.join(DOC_DIR, 'build')
DOC_HTML_DIR  = File.join(DOC_BUILD_DIR, 'html')
DOC_GEN_DIR   = File.join(DOC_DIR, '_generated')
DOC_SITE_DIR  = File.join(PROJECT_ROOT, 'docs')
LATEXMKRC     = File.join(MANUAL_DIR, 'latexmkrc')

# package => main file of its manual (easy_doc/<package>/<main>.tex)
MANUALS = {
  'easyeqn'    => 'doceqn',
  'easymat'    => 'docmat',
  'easybmat'   => 'docbmat',
  'easytable'  => 'doctable',
  'easyvector' => 'docvector',
  'easybib'    => 'docbib'
}.freeze

STY_FILES = Dir[File.join(TEX_DIR, '*.sty')].sort

def command_string(*cmd)
  cmd.flatten.map { |part| Shellwords.escape(part.to_s) }.join(' ')
end

def yellow_sh(*cmd)
  puts command_string(*cmd).yellow
  sh(*cmd)
end

def tool_on_path?(name)
  ENV.fetch('PATH', '').split(File::PATH_SEPARATOR).any? do |dir|
    exe = File.join(dir, name)
    File.file?(exe) && File.executable?(exe)
  end
end

def require_tools(*names)
  missing = names.reject { |n| tool_on_path?(n) }
  abort "missing tools: #{missing.join(', ')} (TeX Live / poppler)".red unless missing.empty?
end

def manual_tex(pkg)
  File.join(MANUAL_DIR, pkg, "#{MANUALS.fetch(pkg)}.tex")
end

def manual_pdf(pkg)
  manual_tex(pkg).sub(/\.tex\z/, '.pdf')
end

desc 'default task: build the PDF manuals'
task default: :pdf

# ----------------------------------------------------------------------------
# PDF manuals
# ----------------------------------------------------------------------------
desc 'build the PDF manuals easy_doc/<package>/doc*.pdf with latexmk'
task :pdf do
  require_tools('latexmk', 'pdflatex')
  MANUALS.each_key do |pkg|
    puts "Manual of #{pkg}".green
    yellow_sh('latexmk', '-cd', '-r', LATEXMKRC, '-silent', manual_tex(pkg))
  end
end

# ----------------------------------------------------------------------------
# Regression tests
# ----------------------------------------------------------------------------
desc 'run the regression tests in tests/ (ENGINE=pdflatex|lualatex|xelatex)'
task :test do
  yellow_sh(File.join(TESTS_DIR, 'run.sh'), ENV.fetch('ENGINE', 'pdflatex'))
end

# ----------------------------------------------------------------------------
# Examples of the manuals, typeset one by one as SVG for the web site.
# Only the files shown with their output in the manual (\EXAMPLE, \EXAMPLEA,
# \EXAMPLESPLIT, \FRAMECODE) are typeset; each one gets the preamble of its
# manual. The SVG are rebuilt only when the example or a .sty file changes.
# ----------------------------------------------------------------------------
EXAMPLE_PREAMBLE = <<~'TEX'
  \documentclass[11pt]{article}
  \usepackage[paperwidth=13.5cm,paperheight=60cm,margin=4mm]{geometry}
  \usepackage{amssymb,color}
  \usepackage{easymat,easybmat,easytable}
  \usepackage[definevectors]{easyvector}
  \usepackage[math]{easyeqn}
  \pagestyle{empty}
  \parindent0pt
TEX

EXAMPLE_EXTRA_PREAMBLE = {
  'easybib' => <<~'TEX'
    \usepackage[definethebibliography]{easybib}
    \newcommand{\AmSTeX}{{$\mathcal{A}$\kern-.1667em
    \lower.5ex\hbox{$\mathcal{M}$}\kern-.125em$\mathcal{S}$}-\TeX}
  TEX
}.freeze

# examples that need another file of the manual after them
EXAMPLE_TAIL = { 'docbib.5' => '\input{docbib.7}' }.freeze

def manual_examples(pkg)
  src = File.read(manual_tex(pkg))
  src.scan(/\\(?:EXAMPLE[A-Z]*|FRAMECODE)\{([^}]+)\}/).flatten
     .map { |n| n.sub(/\.tex\z/, '') }.uniq
end

def example_targets
  MANUALS.keys.flat_map do |pkg|
    manual_examples(pkg).map do |name|
      [pkg, name,
       File.join(MANUAL_DIR, pkg, 'examples', "#{name}.tex"),
       File.join(DOC_GEN_DIR, pkg, "#{name}.svg")]
    end
  end
end

def typeset_example(pkg, name, src, svg)
  work = File.join(DOC_BUILD_DIR, 'examples', pkg)
  FileUtils.mkdir_p(work)
  FileUtils.mkdir_p(File.dirname(svg))
  job     = "ex-#{name}" # not "#{name}": TeX would find the example itself
  wrapper = File.join(work, "#{job}.tex")
  File.write(wrapper, EXAMPLE_PREAMBLE + EXAMPLE_EXTRA_PREAMBLE.fetch(pkg, '') +
                      "\\begin{document}\n\\input{#{name}}\n#{EXAMPLE_TAIL.fetch(name, '')}\n\\end{document}\n")
  texinputs = [File.dirname(src), File.join(TEX_DIR, ''), ''].join(File::PATH_SEPARATOR)
  env = { 'TEXINPUTS' => "#{texinputs}#{File::PATH_SEPARATOR}" }
  Dir.chdir(work) do
    # three runs at most: easyeqn numbers an equation once it is referenced
    3.times do
      ok = system(env, 'pdflatex', '-interaction=nonstopmode', '-halt-on-error',
                  "#{job}.tex", out: File::NULL)
      return false unless ok
      break unless File.read("#{job}.log", mode: 'rb').include?('Rerun')
    end
    system('pdfcrop', '--margins', '4', "#{job}.pdf", "#{job}-crop.pdf", out: File::NULL) or return false
    system('pdftocairo', '-svg', "#{job}-crop.pdf", svg) or return false
  end
  FileUtils.cp(src, svg.sub(/\.svg\z/, '.tex'))
  true
end

desc 'typeset the examples of the manuals as SVG in doc_generate/_generated/'
task :examples do
  require_tools('pdflatex', 'pdfcrop', 'pdftocairo')
  failed = []
  example_targets.each do |pkg, name, src, svg|
    next if File.exist?(svg) && File.mtime(svg) >= ([src] + STY_FILES).map { |f| File.mtime(f) }.max

    puts "example #{pkg}/#{name}".yellow
    failed << "#{pkg}/#{name}" unless typeset_example(pkg, name, src, svg)
  end
  if failed.empty?
    puts 'all examples typeset'.green
  else
    abort "examples that failed (logs in #{File.join(DOC_BUILD_DIR, 'examples')}): #{failed.join(', ')}".red
  end
end

# ----------------------------------------------------------------------------
# Web site (Sphinx). The tools come from the conda environment `doxygen-doc`
# (the same one used for the other projects, see doc_generate/README-DOC.md);
# DOC_CONDA_ENV overrides its name. If sphinx-build is already on PATH
# (environment active) it is used directly.
# ----------------------------------------------------------------------------
def sphinx_command
  cmd = ['sphinx-build', '-M', 'html', DOC_DIR, DOC_BUILD_DIR, '--keep-going', '-j', 'auto']
  return cmd if tool_on_path?('sphinx-build')

  conda = ENV['CONDA_EXE']
  conda = 'conda' if conda.nil? || conda.empty?
  env   = ENV.fetch('DOC_CONDA_ENV', 'doxygen-doc')
  [conda, 'run', '--no-capture-output', '-n', env, *cmd]
end

desc 'copy the PDF manuals into the web site sources'
task doc_pdf: :pdf do
  dest = File.join(DOC_GEN_DIR, 'pdf')
  FileUtils.mkdir_p(dest)
  MANUALS.each_key { |pkg| FileUtils.cp(manual_pdf(pkg), dest) }
end

desc 'build the web site (examples + PDF manuals + Sphinx) in doc_generate/build/html'
task doc: %i[examples doc_pdf] do
  yellow_sh(*sphinx_command)
  index = File.join(DOC_HTML_DIR, 'index.html')
  abort "Sphinx produced no #{index}".red unless File.exist?(index)
  puts "Documentation: #{index}".green
end

desc 'build the web site and copy it into docs/ (published web pages)'
task doc_install: :doc do
  FileUtils.mkdir_p(DOC_SITE_DIR)
  # replace the old site, keeping .nojekyll (needed by GitHub Pages)
  Dir.children(DOC_SITE_DIR).each do |entry|
    next if entry == '.nojekyll'

    FileUtils.rm_rf(File.join(DOC_SITE_DIR, entry))
  end
  FileUtils.cp_r(File.join(DOC_HTML_DIR, '.'), DOC_SITE_DIR)
  FileUtils.touch(File.join(DOC_SITE_DIR, '.nojekyll'))
  puts "Documentation updated in #{DOC_SITE_DIR}".green
end

desc 'remove the generated files of the web site (docs/ is left alone)'
task :doc_clean do
  [DOC_BUILD_DIR, DOC_GEN_DIR].each { |d| FileUtils.rm_rf(d) }
end

desc 'remove the LaTeX auxiliary files of the manuals and of the tests'
task :clean do
  MANUALS.each_key do |pkg|
    yellow_sh('latexmk', '-cd', '-r', LATEXMKRC, '-c', '-silent', manual_tex(pkg))
  end
  FileUtils.rm_rf(File.join(TESTS_DIR, 'build'))
end

# ----------------------------------------------------------------------------
# CTAN upload (see ctan/SUBMISSION.md for the data of the upload form).
#
# build_ctan/easy.zip contains, as CTAN asks:
#   easy/          README.md, LICENSE (LPPL 1.3c), CHANGELOG.md, easy.png,
#                  tex/*.sty, easy_doc/ (PDF manuals and their sources)
#   easy.tds.zip   the same files in the TeX Directory Structure
# No auxiliary, hidden or generated-by-tools files; files 0644, dirs 0755.
# ----------------------------------------------------------------------------
CTAN_NAME      = 'easy'
CTAN_BUILD_DIR = File.join(PROJECT_ROOT, 'build_ctan')
CTAN_DATA      = File.join(PROJECT_ROOT, 'ctan', 'SUBMISSION.md')

def ctan_release_version
  File.read(File.join(PROJECT_ROOT, 'README.md'))[/^Release (\S+)/, 1] or abort 'no "Release x.y" line in README.md'.red
end

# [source, destination relative to easy/] of every file of the upload
def ctan_files
  files = %w[README.md LICENSE CHANGELOG.md].map { |f| [File.join(PROJECT_ROOT, f), f] }
  files << [File.join(DOC_DIR, '_static', 'logo.png'), 'easy.png'] # small copy of easy.png
  STY_FILES.each { |f| files << [f, "tex/#{File.basename(f)}"] }
  files << [LATEXMKRC, 'easy_doc/latexmkrc']
  files << [File.join(MANUAL_DIR, 'common', 'easydoc.sty'), 'easy_doc/common/easydoc.sty']
  MANUALS.each_key do |pkg|
    files << [manual_tex(pkg), "easy_doc/#{pkg}/#{File.basename(manual_tex(pkg))}"]
    files << [manual_pdf(pkg), "easy_doc/#{pkg}/#{File.basename(manual_pdf(pkg))}"]
    Dir[File.join(MANUAL_DIR, pkg, 'examples', '*.tex')].sort.each do |ex|
      files << [ex, "easy_doc/#{pkg}/examples/#{File.basename(ex)}"]
    end
  end
  files
end

# TDS location of a file of the upload
def ctan_tds_path(rel)
  case rel
  when %r{\Atex/(.+\.sty)\z}           then "tex/latex/#{CTAN_NAME}/#{Regexp.last_match(1)}"
  when %r{\Aeasy_doc/\w+/(doc\w+\.pdf)\z} then "doc/latex/#{CTAN_NAME}/#{Regexp.last_match(1)}"
  when %r{\Aeasy_doc/(.+)\z}           then "source/latex/#{CTAN_NAME}/#{Regexp.last_match(1)}"
  else "doc/latex/#{CTAN_NAME}/#{rel}"
  end
end

def ctan_checks(files)
  problems = []
  files.each do |src, rel|
    problems << "missing #{src}" unless File.file?(src)
    problems << "bad name #{rel}" if rel =~ /\s|[^\w.\/-]/ || rel.split('/').any? { |p| p.start_with?('.') }
  end
  # every package must declare the same release date
  dates = STY_FILES.to_h { |f| [File.basename(f), File.read(f)[/\\ProvidesPackage\{\w+\}\[(\d{4}\/\d\d\/\d\d)/, 1]] }
  problems << "\\ProvidesPackage dates differ: #{dates}" if dates.values.uniq.size != 1
  problems.concat(ctan_upload_rules(files))
  problems.concat(ctan_version_checks)
  problems
end

TEXT_EXT = %w[.sty .tex .md .bib].freeze

# rules of https://ctan.org/help/upload-pkg and of the CTAN upload addendum
def ctan_upload_rules(files)
  problems = []
  # file names are compared after lowercasing
  files.group_by { |_, rel| rel.downcase }.each_value do |same|
    problems << "names differ only in case: #{same.map(&:last).join(', ')}" if same.size > 1
  end
  files.each do |src, rel|
    next unless File.file?(src)
    problems << "empty file #{rel}" if File.zero?(src)
    problems << "symbolic link #{rel}" if File.symlink?(src)
    next unless TEXT_EXT.include?(File.extname(rel)) || %w[LICENSE latexmkrc].include?(File.basename(rel))
    text = File.binread(src)
    problems << "CR line endings in #{rel} (LF only)" if text.include?("\r")
    problems << "#{rel} is not UTF-8" unless text.dup.force_encoding('UTF-8').valid_encoding?
    problems << "byte order mark in #{rel}" if text.start_with?("\xEF\xBB\xBF".b)
    problems << "non-canonical CTAN URL (tex-archive) in #{rel}" if text =~ %r{ctan\.org/tex-archive}
  end
  problems << 'README.md missing' unless files.any? { |_, rel| rel == 'README.md' }
  problems
end

# The version identifier must be the same everywhere and match the
# "Version" field of the upload form (CTAN upload addendum, section 3).
def ctan_version_checks
  problems = []
  version  = ctan_release_version
  log      = File.read(File.join(PROJECT_ROOT, 'CHANGELOG.md'))
  top      = log[/^## (.+)$/, 1].to_s
  problems << "CHANGELOG.md has an \"Unreleased\" section: give it a release number" if top =~ /unreleased/i
  problems << "first CHANGELOG.md section is \"#{top}\", README.md says release #{version}" unless top.start_with?("#{version} ")
  form = File.read(CTAN_DATA)[/^\| Version \| `([^`]+)`/, 1].to_s
  problems << "Version in #{File.basename(CTAN_DATA)} is \"#{form}\", README.md says release #{version}" unless form.start_with?("#{version} ")
  date = File.read(STY_FILES.first)[/\\ProvidesPackage\{\w+\}\[(\d{4}\/\d\d\/\d\d)/, 1].to_s.tr("/", "-")
  problems << "date in #{File.basename(CTAN_DATA)} (#{form}) differs from \\ProvidesPackage (#{date})" unless form.end_with?(" #{date}")
  problems << "CHANGELOG.md date (#{top}) differs from \\ProvidesPackage (#{date})" unless top.include?(date.to_s)
  # No modification-time test on the manuals: `ctan` depends on `pdf`, and
  # latexmk has just rebuilt every manual whose sources changed in content.
  # Comparing mtimes gives false alarms after a git checkout or clone, which
  # rewrites PDFs and sources together in arbitrary order.
  problems
end

def zip_dir(parent, entries, zipfile)
  FileUtils.rm_f(zipfile)
  # -X: no extra attributes (no uid/gid, no macOS resource forks)
  Dir.chdir(parent) { sh('zip', '-r', '-X', '-q', zipfile, *entries) }
end

desc 'prepare the CTAN upload build_ctan/easy.zip (runs the tests and builds the manuals first)'
task ctan: %i[test pdf] do
  require_tools('zip', 'unzip')
  files    = ctan_files
  problems = ctan_checks(files)
  abort "CTAN checks failed:\n  #{problems.join("\n  ")}".red unless problems.empty?

  version = ctan_release_version
  stage   = File.join(CTAN_BUILD_DIR, 'stage')
  tds     = File.join(CTAN_BUILD_DIR, 'tds')
  FileUtils.rm_rf(CTAN_BUILD_DIR)
  files.each do |src, rel|
    [File.join(stage, CTAN_NAME, rel), File.join(tds, ctan_tds_path(rel))].each do |dest|
      FileUtils.mkdir_p(File.dirname(dest))
      FileUtils.cp(src, dest)
      File.chmod(0o644, dest)
    end
  end
  [stage, tds].each { |d| Dir.glob(File.join(d, '**', '*/')).each { |dir| File.chmod(0o755, dir) } }

  zip_dir(tds, %w[tex doc source], File.join(stage, "#{CTAN_NAME}.tds.zip"))
  File.chmod(0o644, File.join(stage, "#{CTAN_NAME}.tds.zip"))
  upload = File.join(CTAN_BUILD_DIR, "#{CTAN_NAME}.zip")
  zip_dir(stage, [CTAN_NAME, "#{CTAN_NAME}.tds.zip"], upload)
  FileUtils.cp(CTAN_DATA, CTAN_BUILD_DIR)
  FileUtils.rm_rf([stage, tds])

  listing = `unzip -Z1 #{Shellwords.escape(upload)}`.split("\n")
  puts "#{File.basename(upload)}: #{listing.size} entries, #{(File.size(upload) / 1024.0).round} KiB, release #{version}".green
  puts "Upload #{upload}\nwith the data in #{File.join(CTAN_BUILD_DIR, File.basename(CTAN_DATA))} (https://ctan.org/upload)".green
end

# ----------------------------------------------------------------------------
# CTAN submission through the API of https://ctan.org/help/submit
#   rake ctan_validate   validate build_ctan/easy.zip (nothing is uploaded)
#   rake upload_to_ctan  validate, then upload (asks for confirmation;
#                        CONFIRM=yes skips the question). It does nothing if
#                        this release is already on CTAN or was already
#                        uploaded from here (stamp file ctan/UPLOADED).
# ----------------------------------------------------------------------------
CTAN_API      = 'https://www.ctan.org/submit'
CTAN_PKG_JSON = "https://www.ctan.org/json/3.0/pkg/#{CTAN_NAME}"
CTAN_STAMP    = File.join(PROJECT_ROOT, 'ctan', 'UPLOADED')
CTAN_UPLOAD   = File.join(CTAN_BUILD_DIR, "#{CTAN_NAME}.zip")

# text of the section "### <title>..." of ctan/SUBMISSION.md, up to the next heading
def ctan_section(title)
  text = File.read(CTAN_DATA)[/^### #{Regexp.escape(title)}[^\n]*\n(.*?)(?=^\#{2,3} |\z)/m, 1]
  abort "no section \"### #{title}\" in #{CTAN_DATA}".red unless text
  text.strip.sub(/\n+-{3,}\z/, '').strip
end

# form fields (names as in https://ctan.org/help/submit); repeated fields are arrays
def ctan_form
  form    = File.read(CTAN_DATA)
  version = form[/^\| Version \| `([^`]+)`/, 1] or abort "no Version in #{CTAN_DATA}".red
  {
    'pkg'          => CTAN_NAME,
    'version'      => version,
    'author'       => 'Enrico Bertolazzi',
    'uploader'     => 'Enrico Bertolazzi',
    'email'        => form[/^\| Uploader email \| (\S+) \|/, 1],
    'update'       => 'true',
    'ctanPath'     => "/macros/latex/contrib/#{CTAN_NAME}",
    'license'      => 'lppl1.3c',
    'home'         => 'https://ebertolazzi.github.io/easy/',
    'bugtracker'   => 'https://github.com/ebertolazzi/easy/issues',
    'repository'   => 'https://github.com/ebertolazzi/easy',
    'topic'        => %w[collection maths matrix table biblio],
    'summary'      => ctan_section('Summary'),
    'description'  => ctan_section('Description'),
    'announcement' => ctan_section('Announcement'),
    'note'         => ctan_section('Notes to the CTAN team')
  }
end

require 'json'

# Hints for the messages of the CTAN submission API (https://ctan.org/help/submit)
CTAN_HINTS = {
  /currently not possible/i            => 'the CTAN upload service is down (server side, not a problem of the package); see https://ctan.org/upload and retry later',
  /Version already exists/i            => 'this version is already on CTAN: give the release a new number (README.md, CHANGELOG.md, ctan/SUBMISSION.md)',
  /Updating non-existent package/i     => "update=true but CTAN has no package \"#{CTAN_NAME}\": check the name",
  /Package already exists/i            => 'update=false but the package exists: the upload must be an update',
  /Missing README/i                    => "README.md must be at the top level of #{CTAN_NAME}/ in the zip",
  /Missing PDF documentation/i         => 'the PDF manuals are missing from the zip: run `rake pdf` and `rake ctan`',
  /Remainder found/i                   => 'the zip contains generated or version-control files: see the file named in the message',
  /top level director/i                => "the zip must contain only #{CTAN_NAME}/ (and #{CTAN_NAME}.tds.zip) at the top level",
  /Empty directory/i                   => 'an empty directory is in the zip',
  /Illegal path in TDS|Empty TDS archive/i => "problem in #{CTAN_NAME}.tds.zip: see `ctan_tds_path` in the Rakefile",
  /URL is not reachable/i              => 'a URL field (home, bugtracker, repository) cannot be reached by CTAN',
  /Field too long|Empty field|Missing field/i => 'fix the field in ctan/SUBMISSION.md or in `ctan_form` (Rakefile)',
  /Topic not found/i                   => 'topic keys: https://www.ctan.org/json/3.0/topics',
  /CTAN path/i                         => "check ctanPath (the current one is shown at #{CTAN_PKG_JSON})"
}.freeze

CTAN_HTTP = {
  200 => 'request accepted',
  404 => 'invalid request (API version or method)',
  409 => 'CTAN refused the request: see the messages above',
  500 => 'internal error of the CTAN server: retry later'
}.freeze

# run curl; returns [http code, body] or aborts with a readable network error
def ctan_curl(url, *args, timeout: 300)
  require 'open3'
  out, err, st = Open3.capture3('curl', '-sS', '--max-time', timeout.to_s, '-o', '-', '-w', "\n%{http_code}", *args, url)
  unless st.success?
    reason = { 6 => 'host not found (DNS / no network?)', 7 => 'connection refused', 28 => "timeout after #{timeout}s",
               35 => 'TLS handshake failed', 60 => 'TLS certificate problem' }[st.exitstatus]
    abort "Network error contacting #{url}: #{reason || "curl exit #{st.exitstatus}"}\n  #{err.strip}".red
  end
  body, _, code = out.rpartition("\n")
  [code.to_i, body]
end

def ctan_parse(body)
  require 'json'
  Array(JSON.parse(body))
rescue JSON::ParserError
  [['ERROR', "unexpected answer (not JSON): #{body.gsub(/<[^>]+>/, ' ').squeeze(" \n").strip[0, 300]}"]]
end

# Is the submission service up? Asks the light `fields` endpoint, so the
# archive is not sent when CTAN is down. Returns nil if up, else a reason.
def ctan_service_down
  code, body = ctan_curl("#{CTAN_API}/fields", '-X', 'POST', timeout: 30)
  return nil if code == 200
  msgs = ctan_parse(body).map { |_, *t| t.join(' ') }.join('; ')
  notice = begin
    _, page = ctan_curl('https://ctan.org/upload', timeout: 30)
    page[/The CTAN Upload Service is[^<]*/].to_s.strip
  rescue SystemExit
    ''
  end
  ["#{CTAN_API}/fields answered HTTP #{code}: #{msgs}", (notice.empty? ? nil : "https://ctan.org/upload says: \"#{notice}\"")].compact.join("\n  ")
end

# POST the form and the archive to CTAN_API/<action>; returns [http code, messages]
def ctan_post(action)
  abort "#{CTAN_UPLOAD} not found: run `rake ctan` first".red unless File.file?(CTAN_UPLOAD)
  form = ctan_form
  args = []
  form.each { |k, v| Array(v).each { |x| args += ['--form-string', "#{k}=#{x}"] } }
  args += ['-F', "file=@#{CTAN_UPLOAD};type=application/zip"]
  code, body = ctan_curl("#{CTAN_API}/#{action}", *args)
  [code, ctan_parse(body)]
end

def ctan_summary
  require 'digest'
  f = ctan_form
  puts "  package   #{f['pkg']} #{f['version']} (update=#{f['update']}, ctanPath=#{f['ctanPath']})"
  puts "  archive   #{CTAN_UPLOAD} (#{(File.size(CTAN_UPLOAD) / 1024.0).round} KiB, sha256 #{Digest::SHA256.file(CTAN_UPLOAD).hexdigest[0, 16]}...)"
  puts "  uploader  #{f['uploader']} <#{f['email']}>, license #{f['license']}, topics #{f['topic'].join(', ')}"
  puts "  texts     summary #{f['summary'].size}, description #{f['description'].size}, " \
       "announcement #{f['announcement'].size}, note #{f['note'].size} characters"
end

# print the messages with hints; true when the request succeeded
def ctan_report(code, messages)
  counts = Hash.new(0)
  messages.each do |level, *text|
    counts[level] += 1
    msg  = text.join(' ')
    line = "  #{level}: #{msg}"
    puts(level == 'ERROR' ? line.red : level == 'WARNING' ? line.yellow : line)
    hint = CTAN_HINTS.find { |re, _| msg =~ re }&.last
    puts "    -> #{hint}" if hint && level != 'INFO'
  end
  puts "  HTTP #{code} (#{CTAN_HTTP.fetch(code, 'unexpected status')}); " \
       "#{counts['ERROR']} errors, #{counts['WARNING']} warnings, #{counts['INFO']} info"
  code == 200 && counts['ERROR'].zero?
end

# version currently on CTAN (nil if it cannot be read)
def ctan_current_version
  code, body = ctan_curl(CTAN_PKG_JSON, timeout: 30)
  code == 200 ? JSON.parse(body).dig('version', 'number') : nil
rescue JSON::ParserError, SystemExit
  nil
end

# reason why this release must not be uploaded again, or nil
def ctan_already_uploaded
  version = ctan_release_version
  if File.file?(CTAN_STAMP) && File.read(CTAN_STAMP)[/^version: (.+)$/, 1].to_s.split.first == version
    return "release #{version} was already uploaded from here (#{File.read(CTAN_STAMP).strip.tr("\n", ', ')})"
  end
  current = ctan_current_version
  puts "CTAN has #{CTAN_NAME} #{current || '(version not readable)'}; this release is #{version}"
  return "release #{version} is already on CTAN (#{CTAN_PKG_JSON})" if current && current.split.first == version
  nil
end

desc 'validate build_ctan/easy.zip with the CTAN submission API (nothing is uploaded)'
task :ctan_validate do
  abort "#{CTAN_UPLOAD} not found: run `rake ctan` first".red unless File.file?(CTAN_UPLOAD)
  puts "CTAN validation (#{CTAN_API}/validate, nothing is uploaded)".yellow
  ctan_summary
  if (down = ctan_service_down)
    abort "CTAN submission service not available, archive not sent:\n  #{down}\n" \
          "Not a problem of the package: retry later (the local checks of `rake validation` still apply).".yellow
  end
  ok = ctan_report(*ctan_post('validate'))
  abort 'CTAN validation failed: fix the errors above, `rake ctan`, then retry'.red unless ok
  puts 'CTAN validation passed'.green
end

desc 'upload build_ctan/easy.zip to CTAN (validates first; skipped if this release was already uploaded; CONFIRM=yes)'
task :upload_to_ctan do
  if (reason = ctan_already_uploaded)
    puts "Nothing to do: #{reason}.".green
    next
  end
  Rake::Task[:ctan_validate].invoke
  unless ENV['CONFIRM'] == 'yes'
    print "Upload #{CTAN_UPLOAD} as #{CTAN_NAME} #{ctan_form['version']} to CTAN? Type yes: "
    answer = $stdin.gets.to_s.strip
    abort 'Upload cancelled'.yellow unless answer == 'yes'
  end
  puts "Uploading to #{CTAN_API}/upload".yellow
  code, messages = ctan_post('upload')
  ok = ctan_report(code, messages)
  abort 'CTAN upload failed: nothing was submitted; fix the errors above and retry'.red unless ok && messages.any? { |_, *t| t.join(' ') =~ /Upload succeeded/ }
  File.write(CTAN_STAMP, "version: #{ctan_form['version']}\nuploaded: #{Time.now.utc.strftime('%Y-%m-%d %H:%M UTC')}\n")
  puts "Uploaded: CTAN sends a confirmation e-mail to #{ctan_form['email']}.".green
  puts "Stamp written to #{CTAN_STAMP}: commit it, so that the upload is not repeated.".green
end

desc 'check everything before a commit: tests, manuals, CTAN rules (ONLINE=yes: also build the zip and validate it at CTAN)'
task validation: %i[test pdf] do
  problems = ctan_checks(ctan_files)
  abort "Validation failed:\n  #{problems.join("\n  ")}".red unless problems.empty?
  puts 'Tests, manuals and CTAN rules: OK'.green
  # files changed by the rebuild (e.g. manuals) must be part of the commit
  changed = `git -C #{Shellwords.escape(PROJECT_ROOT)} status --porcelain`.lines.map(&:strip)
  unless changed.empty?
    puts "Files not yet committed (check they belong to the commit):\n  #{changed.join("\n  ")}".yellow
  end
  if ENV['ONLINE'] == 'yes'
    Rake::Task[:ctan].invoke
    Rake::Task[:ctan_validate].invoke
  else
    puts 'CTAN online validation skipped (ONLINE=yes to run it; nothing is uploaded)'.yellow
  end
end
