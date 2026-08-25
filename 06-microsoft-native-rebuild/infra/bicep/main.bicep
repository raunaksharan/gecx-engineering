targetScope = 'resourceGroup'

@description('Deployment region')
param location string = resourceGroup().location

resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'gecx-laworkspace'
  location: location
  properties: {
    retentionInDays: 30
  }
}

output workspaceName string = logAnalytics.name
