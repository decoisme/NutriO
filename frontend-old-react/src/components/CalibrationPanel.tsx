import React, { useState } from 'react';
import { CircleDollarSign, CreditCard, Hand, Ruler, Scale, Utensils, X } from 'lucide-react';
import { CalibrationData } from '../types';

interface CalibrationPanelProps {
  currentPortion: number;
  onCalibrate: (data: CalibrationData) => void;
  onClose: () => void;
  loading: boolean;
}

const referenceObjects = [
  { value: 'coin', label: 'Coin', description: 'Typical coin diameter', defaultSize: '24', Icon: CircleDollarSign },
  { value: 'credit_card', label: 'Card', description: 'Standard card width', defaultSize: '85.6', Icon: CreditCard },
  { value: 'hand', label: 'Hand', description: 'Approximate hand width', defaultSize: '80', Icon: Hand },
  { value: 'plate', label: 'Plate', description: 'Plate diameter', defaultSize: '250', Icon: Utensils },
  { value: 'manual', label: 'Exact weight', description: 'Enter a measured weight', defaultSize: '', Icon: Scale }
] as const;

const CalibrationPanel: React.FC<CalibrationPanelProps> = ({ currentPortion, onCalibrate, onClose, loading }) => {
  const [referenceObject, setReferenceObject] = useState<CalibrationData['reference_object']>('coin');
  const [referenceSize, setReferenceSize] = useState('24');
  const [manualWeight, setManualWeight] = useState(currentPortion.toString());

  const handleObjectChange = (value: CalibrationData['reference_object']) => {
    setReferenceObject(value);
    const selected = referenceObjects.find((object) => object.value === value);
    if (selected?.defaultSize) setReferenceSize(selected.defaultSize);
  };

  const isValid = referenceObject === 'manual'
    ? Boolean(manualWeight) && Number(manualWeight) > 0
    : Boolean(referenceSize) && Number(referenceSize) > 0;

  const handleSubmit = () => {
    const calibrationData: CalibrationData = { reference_object: referenceObject };
    if (referenceObject === 'manual') calibrationData.manual_weight_g = Number(manualWeight);
    else calibrationData.reference_size_mm = Number(referenceSize);
    onCalibrate(calibrationData);
  };

  return (
    <div className="fixed inset-0 z-50 flex items-end justify-center bg-black/70 p-0 backdrop-blur-md sm:items-center sm:p-5">
      <section role="dialog" aria-modal="true" aria-labelledby="calibration-title" className="max-h-[92vh] w-full max-w-xl overflow-y-auto rounded-t-[1.75rem] border border-white/10 bg-[#111214] shadow-2xl sm:rounded-[1.75rem]">
        <header className="sticky top-0 z-10 flex items-start justify-between border-b border-white/10 bg-[#111214] px-5 py-5 sm:px-8">
          <div>
            <p className="editorial-kicker">Food journal · Serving</p>
            <h2 id="calibration-title" className="editorial-title mt-2 text-3xl">Adjust your portion.</h2>
          </div>
          <button type="button" onClick={onClose} disabled={loading} aria-label="Close calibration" className="inline-flex h-10 w-10 items-center justify-center text-muted transition-colors hover:bg-sage/60 hover:text-ink disabled:opacity-50">
            <X aria-hidden="true" size={19} />
          </button>
        </header>

        <div className="space-y-7 px-5 py-6 sm:px-8 sm:py-8">
          <div className="flex items-center justify-between border-y border-line py-4">
            <span className="text-sm text-muted">Current estimate</span>
            <span className="tabular-nums text-xl font-semibold">{currentPortion} <span className="text-sm font-normal text-muted">g</span></span>
          </div>

          <fieldset>
            <legend className="mb-3 text-sm font-semibold">How would you like to adjust it?</legend>
            <div className="grid grid-cols-2 gap-2 sm:grid-cols-3">
              {referenceObjects.map(({ value, label, description, Icon }) => (
                <label key={value} className={`cursor-pointer border p-3 transition-colors ${referenceObject === value ? 'border-white bg-white/[0.08]' : 'border-line hover:border-[#71717A]'}`}>
                  <input
                    type="radio"
                    name="reference"
                    value={value}
                    checked={referenceObject === value}
                    onChange={() => handleObjectChange(value)}
                    className="sr-only"
                  />
                  <span className="flex items-center gap-2 text-sm font-medium"><Icon aria-hidden="true" size={16} className="text-botanical" />{label}</span>
                  <span className="mt-2 block text-xs leading-5 text-muted">{description}</span>
                </label>
              ))}
            </div>
          </fieldset>

          {referenceObject === 'manual' ? (
            <div>
              <label htmlFor="manual-weight" className="block text-sm font-medium">Measured weight <span className="text-muted">(g)</span></label>
              <div className="mt-2 flex items-center border-b border-line focus-within:border-botanical">
                <input id="manual-weight" type="number" min="1" step="1" value={manualWeight} onChange={(event) => setManualWeight(event.target.value)} className="min-h-12 w-full bg-transparent px-1 text-lg tabular-nums outline-none" placeholder="e.g. 180" />
                <span className="pr-2 text-sm text-muted">g</span>
              </div>
              <p className="mt-2 text-xs text-muted">Use a scale reading if you have one.</p>
            </div>
          ) : (
            <div>
              <label htmlFor="reference-size" className="block text-sm font-medium">Known reference size <span className="text-muted">(mm)</span></label>
              <div className="mt-2 flex items-center border-b border-line focus-within:border-botanical">
                <input id="reference-size" type="number" min="1" step="0.1" value={referenceSize} onChange={(event) => setReferenceSize(event.target.value)} className="min-h-12 w-full bg-transparent px-1 text-lg tabular-nums outline-none" placeholder="e.g. 24" />
                <span className="pr-2 text-sm text-muted">mm</span>
              </div>
              <p className="mt-2 text-xs text-muted">Enter the actual size of the reference object in the image.</p>
            </div>
          )}

          <p className="flex gap-2 border-t border-line pt-4 text-xs leading-5 text-muted">
            <Ruler aria-hidden="true" size={15} className="mt-0.5 shrink-0 text-botanical" />
            Portion size and nutrition remain estimates. Reference-object adjustment is available only to the extent supported by the analysis service.
          </p>

          <div className="flex flex-col-reverse gap-3 border-t border-line pt-5 sm:flex-row sm:justify-end">
            <button type="button" onClick={onClose} disabled={loading} className="min-h-11 rounded-full border border-white/10 px-5 text-sm font-medium transition-colors hover:bg-white/[0.06] disabled:opacity-50">Cancel</button>
            <button type="button" onClick={handleSubmit} disabled={loading || !isValid} className="min-h-11 bg-[#F4F4F5] px-6 text-sm font-semibold text-[#09090B] transition-colors hover:bg-[#D4D4D8] disabled:cursor-not-allowed disabled:opacity-50">
              {loading ? 'Applying…' : 'Apply adjustment'}
            </button>
          </div>
        </div>
      </section>
    </div>
  );
};

export default CalibrationPanel;
