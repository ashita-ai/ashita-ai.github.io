require 'cgi'

# Set the image before Liquid, including jekyll-seo-tag, JSON-LD and the feed.
Jekyll::Hooks.register :site, :post_read do |site|
  (site.pages + site.documents).each do |page|
    next unless page.output_ext == '.html'
    image = page.data['image']
    path = image.is_a?(Hash) ? image['path'] : image
    next if path && path != '/assets/images/og/default.png'

    alt = (image.is_a?(Hash) && image['alt']) || page.data['title'] || site.config['title']
    slug = page.url.sub(/\.html$/, '').split('/').reject(&:empty?).join('-')
    slug = 'default' if slug.empty?
    page.data['image'] = {
      'path' => "/assets/images/og/#{slug}.png",
      'width' => 1200, 'height' => 630,
      'alt' => CGI.escapeHTML(alt.to_s)
    }
  end
end

# Include plain HTML and redirects that never pass through a Jekyll layout.
Jekyll::Hooks.register :site, :post_write do |site|
  script = File.join(site.source, 'scripts', 'generate_og_images.py')
  abort 'Link preview generation failed' unless system('python3', script, '--site', site.dest)
end
