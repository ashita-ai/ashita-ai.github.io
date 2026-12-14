#!/usr/bin/env ruby
# frozen_string_literal: true

require 'csv'
require 'json'

root = File.expand_path('..', __dir__)
data_dir = File.join(root, 'assets/data/conflict-detection')
csv_path = File.join(data_dir, 'conflict-labels.csv')
# Pin the two public data files. Any new file or content change requires review.
require 'digest'
expected = {
  'conflict-labels.csv' => '9eb56ab5b7a7045bf9445b5976fe2b00d13450d5a33e71389d10ec201d2ef41a',
  'teaching-set.jsonl' => '3e9ca10a18c45364e3d7fecc7ddcbbdc0873ae92073e52e10da92a87fc86d563'
}
unless Dir.children(data_dir).sort == (expected.keys + ['README.md']).sort
  abort 'Unexpected files in conflict-detection data. Review before publishing.'
end
expected.each do |name, digest|
  file = File.join(data_dir, name)
  abort "Review changes to #{name} before publishing." unless Digest::SHA256.file(file).hexdigest == digest
end
csv = CSV.read(csv_path, headers: true).map(&:to_h).to_h { |row| [row.fetch('pair_id'), row] }
abort 'Unexpected pair count' unless csv.size == 2772
puts 'Verified the conflict-detection file list and published snapshots.'
