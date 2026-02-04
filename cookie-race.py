def queueRequests(target, wordlists):
    engine = RequestEngine(endpoint=target.endpoint,
                           concurrentConnections=30,
                           requestsPerConnection=100,
                           pipeline=False
                           )

    # Read session IDs from clipboard
    clipboard_content = wordlists.clipboard
    session_ids = []
    
    # Convert Java ArrayList to Python list
    for i in range(clipboard_content.size()):
        sess = clipboard_content.get(i).strip()
        if sess:
            session_ids.append(sess)
    
    print("Loaded %d session IDs from clipboard" % len(session_ids))
    
    # Queue requests with different session IDs
    for sess in session_ids:
        engine.queue(target.req, sess, gate='race1')

    # Send all requests simultaneously
    engine.openGate('race1')
    
    engine.complete(timeout=60)


def handleResponse(req, interesting):
    table.add(req)