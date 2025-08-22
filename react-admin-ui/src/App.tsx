import React, { useState, useEffect } from 'react';
import {
  Button, TextField, Typography, Box, Stack, Card, CardContent,
  Select, MenuItem, FormControl, InputLabel, Chip, Alert,
  Table, TableBody, TableCell, TableContainer, TableHead, TableRow,
  Paper, CircularProgress, Tabs, Tab, Grid
} from '@mui/material';

interface Model {
  id: string;
  name: string;
  framework: string;
  status: string;
  created_at: string;
}

interface Deployment {
  id: string;
  name: string;
  status: string;
  endpoint_url?: string;
  gpu_type: string;
  replicas: number;
  created_at: string;
}

interface TabPanelProps {
  children?: React.ReactNode;
  index: number;
  value: number;
}

function TabPanel(props: TabPanelProps) {
  const { children, value, index, ...other } = props;
  return (
    <div hidden={value !== index} {...other}>
      {value === index && <Box sx={{ p: 3 }}>{children}</Box>}
    </div>
  );
}

const App: React.FC = () => {
  const [tabValue, setTabValue] = useState(0);
  const [models, setModels] = useState<Model[]>([]);
  const [deployments, setDeployments] = useState<Deployment[]>([]);
  const [loading, setLoading] = useState(false);
  const [output, setOutput] = useState('');
  
  // Model form state
  const [modelName, setModelName] = useState('');
  const [modelFramework, setModelFramework] = useState('');
  const [modelPath, setModelPath] = useState('');
  
  // Deployment form state
  const [deploymentName, setDeploymentName] = useState('');
  const [selectedModelId, setSelectedModelId] = useState('');
  const [gpuType, setGpuType] = useState('');
  
  // Inference state
  const [selectedDeploymentId, setSelectedDeploymentId] = useState('');
  const [inferenceInput, setInferenceInput] = useState('');
  const [inferenceOutput, setInferenceOutput] = useState('');

  useEffect(() => {
    fetchModels();
    fetchDeployments();
  }, []);

  const fetchModels = async () => {
    try {
      // Mock data for demo - replace with actual API call
      setModels([
        { id: '1', name: 'llama-7b-chat', framework: 'huggingface', status: 'ready', created_at: new Date().toISOString() },
        { id: '2', name: 'stable-diffusion-v2', framework: 'pytorch', status: 'ready', created_at: new Date().toISOString() }
      ]);
    } catch (error) {
      console.error('Failed to fetch models:', error);
    }
  };

  const fetchDeployments = async () => {
    try {
      // Mock data for demo - replace with actual API call
      setDeployments([
        { id: '1', name: 'chat-prod', status: 'running', gpu_type: 'nvidia-a100', replicas: 2, created_at: new Date().toISOString() }
      ]);
    } catch (error) {
      console.error('Failed to fetch deployments:', error);
    }
  };

  const registerModel = async () => {
    if (!modelName.trim() || !modelFramework || !modelPath.trim()) {
      setOutput('❌ Please fill in all model fields');
      return;
    }

    setLoading(true);
    try {
      // Mock API call - replace with actual backend
      await new Promise(resolve => setTimeout(resolve, 2000));
      
      const newModel = {
        id: Date.now().toString(),
        name: modelName,
        framework: modelFramework,
        status: 'ready',
        created_at: new Date().toISOString()
      };
      
      setModels(prev => [...prev, newModel]);
      setOutput(`✅ Registered model: ${modelName}`);
      setModelName('');
      setModelFramework('');
      setModelPath('');
    } catch (error) {
      setOutput(`❌ Error: ${error}`);
    } finally {
      setLoading(false);
    }
  };

  const createDeployment = async () => {
    if (!deploymentName.trim() || !selectedModelId || !gpuType) {
      setOutput('❌ Please fill in all deployment fields');
      return;
    }

    setLoading(true);
    try {
      // Mock API call - replace with actual backend
      await new Promise(resolve => setTimeout(resolve, 3000));
      
      const newDeployment = {
        id: Date.now().toString(),
        name: deploymentName,
        status: 'running',
        gpu_type: gpuType,
        replicas: 1,
        created_at: new Date().toISOString()
      };
      
      setDeployments(prev => [...prev, newDeployment]);
      setOutput(`✅ Created deployment: ${deploymentName}`);
      setDeploymentName('');
      setSelectedModelId('');
      setGpuType('');
    } catch (error) {
      setOutput(`❌ Error: ${error}`);
    } finally {
      setLoading(false);
    }
  };

  const runInference = async () => {
    if (!selectedDeploymentId || !inferenceInput.trim()) {
      setOutput('❌ Please select deployment and provide input');
      return;
    }

    setLoading(true);
    try {
      // Mock inference - replace with actual API call
      await new Promise(resolve => setTimeout(resolve, 1500));
      
      const mockOutput = {
        response: `AI Assistant: Based on your input "${inferenceInput}", here's my response...`,
        tokens_generated: 150,
        confidence: 0.95
      };
      
      setInferenceOutput(JSON.stringify(mockOutput, null, 2));
      setOutput(`✅ Inference completed (250ms)`);
    } catch (error) {
      setOutput(`❌ Error: ${error}`);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status.toLowerCase()) {
      case 'running': case 'ready': return 'success';
      case 'pending': case 'building': case 'deploying': return 'warning';
      case 'failed': return 'error';
      default: return 'default';
    }
  };

  return (
    <Box sx={{ p: 4, maxWidth: 1200, mx: 'auto' }}>
      <Typography variant="h3" gutterBottom align="center">
        🚀 Inferless Platform
      </Typography>
      <Typography variant="subtitle1" align="center" color="text.secondary" sx={{ mb: 4 }}>
        Deploy Machine Learning Models in Minutes - Serverless GPU Inference
      </Typography>

      <Tabs value={tabValue} onChange={(_, newValue) => setTabValue(newValue)} sx={{ mb: 3 }}>
        <Tab label="Models" />
        <Tab label="Deployments" />
        <Tab label="Inference" />
      </Tabs>

      {/* Models Tab */}
      <TabPanel value={tabValue} index={0}>
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>Register New Model</Typography>
                <Stack spacing={2}>
                  <TextField
                    label="Model Name"
                    value={modelName}
                    onChange={(e) => setModelName(e.target.value)}
                    size="small"
                    fullWidth
                  />
                  <FormControl size="small" fullWidth>
                    <InputLabel>Framework</InputLabel>
                    <Select
                      value={modelFramework}
                      label="Framework"
                      onChange={(e) => setModelFramework(e.target.value)}
                    >
                      <MenuItem value="pytorch">PyTorch</MenuItem>
                      <MenuItem value="tensorflow">TensorFlow</MenuItem>
                      <MenuItem value="huggingface">Hugging Face</MenuItem>
                      <MenuItem value="onnx">ONNX</MenuItem>
                    </Select>
                  </FormControl>
                  <TextField
                    label="Model Path"
                    value={modelPath}
                    onChange={(e) => setModelPath(e.target.value)}
                    size="small"
                    fullWidth
                    placeholder="s3://bucket/model.pt or huggingface/model-name"
                  />
                  <Button 
                    onClick={registerModel} 
                    variant="contained" 
                    disabled={loading}
                    startIcon={loading ? <CircularProgress size={20} /> : null}
                  >
                    Register Model
                  </Button>
                </Stack>
              </CardContent>
            </Card>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <TableContainer component={Paper}>
              <Table>
                <TableHead>
                  <TableRow>
                    <TableCell>Name</TableCell>
                    <TableCell>Framework</TableCell>
                    <TableCell>Status</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {models.map((model) => (
                    <TableRow key={model.id}>
                      <TableCell>{model.name}</TableCell>
                      <TableCell>{model.framework}</TableCell>
                      <TableCell>
                        <Chip 
                          label={model.status} 
                          color={getStatusColor(model.status) as any}
                          size="small"
                        />
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </TableContainer>
          </Grid>
        </Grid>
      </TabPanel>

      {/* Deployments Tab */}
      <TabPanel value={tabValue} index={1}>
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>Create Deployment</Typography>
                <Stack spacing={2}>
                  <TextField
                    label="Deployment Name"
                    value={deploymentName}
                    onChange={(e) => setDeploymentName(e.target.value)}
                    size="small"
                    fullWidth
                  />
                  <FormControl size="small" fullWidth>
                    <InputLabel>Model</InputLabel>
                    <Select
                      value={selectedModelId}
                      label="Model"
                      onChange={(e) => setSelectedModelId(e.target.value)}
                    >
                      {models.filter(m => m.status === 'ready').map((model) => (
                        <MenuItem key={model.id} value={model.id}>
                          {model.name} ({model.framework})
                        </MenuItem>
                      ))}
                    </Select>
                  </FormControl>
                  <FormControl size="small" fullWidth>
                    <InputLabel>GPU Type</InputLabel>
                    <Select
                      value={gpuType}
                      label="GPU Type"
                      onChange={(e) => setGpuType(e.target.value)}
                    >
                      <MenuItem value="nvidia-tesla-t4">NVIDIA Tesla T4</MenuItem>
                      <MenuItem value="nvidia-tesla-v100">NVIDIA Tesla V100</MenuItem>
                      <MenuItem value="nvidia-a100">NVIDIA A100</MenuItem>
                      <MenuItem value="nvidia-a10g">NVIDIA A10G</MenuItem>
                    </Select>
                  </FormControl>
                  <Button 
                    onClick={createDeployment} 
                    variant="contained"
                    disabled={loading}
                    startIcon={loading ? <CircularProgress size={20} /> : null}
                  >
                    Deploy Model
                  </Button>
                </Stack>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12} md={6}>
            <TableContainer component={Paper}>
              <Table>
                <TableHead>
                  <TableRow>
                    <TableCell>Name</TableCell>
                    <TableCell>GPU</TableCell>
                    <TableCell>Status</TableCell>
                    <TableCell>Replicas</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {deployments.map((deployment) => (
                    <TableRow key={deployment.id}>
                      <TableCell>{deployment.name}</TableCell>
                      <TableCell>{deployment.gpu_type}</TableCell>
                      <TableCell>
                        <Chip 
                          label={deployment.status} 
                          color={getStatusColor(deployment.status) as any}
                          size="small"
                        />
                      </TableCell>
                      <TableCell>{deployment.replicas}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </TableContainer>
          </Grid>
        </Grid>
      </TabPanel>

      {/* Inference Tab */}
      <TabPanel value={tabValue} index={2}>
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>Run Inference</Typography>
                <Stack spacing={2}>
                  <FormControl size="small" fullWidth>
                    <InputLabel>Deployment</InputLabel>
                    <Select
                      value={selectedDeploymentId}
                      label="Deployment"
                      onChange={(e) => setSelectedDeploymentId(e.target.value)}
                    >
                      {deployments.filter(d => d.status === 'running').map((deployment) => (
                        <MenuItem key={deployment.id} value={deployment.id}>
                          {deployment.name}
                        </MenuItem>
                      ))}
                    </Select>
                  </FormControl>
                  <TextField
                    label="Input Text/Prompt"
                    value={inferenceInput}
                    onChange={(e) => setInferenceInput(e.target.value)}
                    multiline
                    rows={3}
                    fullWidth
                    placeholder="Enter your prompt or input text..."
                  />
                  <Button 
                    onClick={runInference} 
                    variant="contained"
                    disabled={loading}
                    startIcon={loading ? <CircularProgress size={20} /> : null}
                  >
                    Run Inference
                  </Button>
                </Stack>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12} md={6}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>Output</Typography>
                <TextField
                  value={inferenceOutput}
                  multiline
                  rows={6}
                  fullWidth
                  variant="outlined"
                  placeholder="Inference results will appear here..."
                  InputProps={{ readOnly: true }}
                />
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      </TabPanel>

      {/* Status Output */}
      {output && (
        <Box sx={{ mt: 3 }}>
          <Alert severity={output.includes('✅') ? 'success' : 'error'}>
            {output}
          </Alert>
        </Box>
      )}
    </Box>
  );
};

export default App;
