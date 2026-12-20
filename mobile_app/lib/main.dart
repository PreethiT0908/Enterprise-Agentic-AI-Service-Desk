import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() {
  runApp(const ServiceDeskApp());
}

class ServiceDeskApp extends StatelessWidget {
  const ServiceDeskApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Enterprise AI Service Desk',
      theme: ThemeData(
        primarySwatch: Colors.indigo,
        useMaterial3: true,
      ),
      home: const IncidentPage(),
    );
  }
}

class IncidentPage extends StatefulWidget {
  const IncidentPage({super.key});

  @override
  State<IncidentPage> createState() => _IncidentPageState();
}

class _IncidentPageState extends State<IncidentPage> {
  final TextEditingController incidentController = TextEditingController();

  bool loading = false;
  String result = '';

  Future<void> submitIncident() async {
    final incident = incidentController.text.trim();

    if (incident.isEmpty) {
      setState(() {
        result = 'Please enter your issue.';
      });
      return;
    }

    setState(() {
      loading = true;
      result = '';
    });

    try {
      final response = await http.post(
        Uri.parse('http://127.0.0.1:8000/api/v1/incidents'),
        headers: {
          'Content-Type': 'application/json',
        },
        body: jsonEncode({
          'description': incident,
        }),
      );

      setState(() {
        loading = false;

        if (response.statusCode == 200 || response.statusCode == 201) {
          final data = jsonDecode(response.body);

          result = const JsonEncoder.withIndent('  ').convert(data);
        } else {
          result =
              'Backend Error\nStatus Code: ${response.statusCode}\n\n${response.body}';
        }
      });
    } catch (e) {
      setState(() {
        loading = false;
        result =
            'Could not connect to the backend.\n\n'
            'Make sure FastAPI is running on port 8000.\n\n'
            'Error: $e';
      });
    }
  }

  @override
  void dispose() {
    incidentController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Enterprise AI Service Desk'),
        centerTitle: true,
      ),
      body: Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(30),
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 800),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Text(
                  'AI IT Service Desk',
                  style: TextStyle(
                    fontSize: 32,
                    fontWeight: FontWeight.bold,
                  ),
                  textAlign: TextAlign.center,
                ),

                const SizedBox(height: 10),

                const Text(
                  'Report your IT issue and let the AI agents troubleshoot it.',
                  style: TextStyle(fontSize: 16),
                  textAlign: TextAlign.center,
                ),

                const SizedBox(height: 30),

                TextField(
                  controller: incidentController,
                  maxLines: 5,
                  decoration: const InputDecoration(
                    labelText: 'Describe your IT issue',
                    hintText:
                        'Example: My VPN is not connecting after password reset',
                    border: OutlineInputBorder(),
                    alignLabelWithHint: true,
                  ),
                ),

                const SizedBox(height: 20),

                SizedBox(
                  height: 50,
                  child: ElevatedButton(
                    onPressed: loading ? null : submitIncident,
                    child: loading
                        ? const CircularProgressIndicator()
                        : const Text(
                            'SUBMIT INCIDENT',
                            style: TextStyle(fontSize: 16),
                          ),
                  ),
                ),

                const SizedBox(height: 30),

                if (result.isNotEmpty)
                  Container(
                    padding: const EdgeInsets.all(20),
                    decoration: BoxDecoration(
                      border: Border.all(),
                      borderRadius: BorderRadius.circular(10),
                    ),
                    child: SelectableText(
                      result,
                      style: const TextStyle(
                        fontSize: 14,
                      ),
                    ),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}