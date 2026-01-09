export type RecordType = 'WEIGHT' | 'BP_AM' | 'BP_PM' | 'FINANCE';

export interface BaseRecord {
  id: string;
  date: string; // YYYY-MM-DD
  timestamp: number;
  type: RecordType;
  diff?: number; // Calculated difference from previous record
  percent?: number; // Calculated percentage change
}

export interface HealthRecord extends BaseRecord {
  value1: number; // Weight (kg) or Systolic BP (mmHg)
  value2?: number; // Diastolic BP (mmHg) - only for BP types
}

export interface FinanceRecord extends BaseRecord {
  total_assets: number;
  market_value: number; // Maybe used for other metrics, but total_assets is main
}

export type RecordItem = HealthRecord | FinanceRecord;

export interface Memo {
  id: number;
  content: string;
  is_todo: boolean;
  is_completed: boolean;
  created_at: number;
  updated_at: number;
}

