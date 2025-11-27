import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import './ProjectStagesModal.scss';

interface ProjectStagesModalProps {
    isOpen: boolean;
    onClose: () => void;
    onSave: (data: ProjectStage) => void;
    userPermissions: UserPermissions;
}

interface ProjectStage {
    project_id: number;
    project_area_id: number;
    stage_name: string;
    stage_description: string;
    budget_value?: number;
    change_note?: string;
    stage_status: string;
}

interface UserPermissions {
    canEditBudget: boolean;
    canEditChangeNote: boolean;
}

const ProjectStagesModal: React.FC<ProjectStagesModalProps> = ({ isOpen, onClose, onSave, userPermissions }) => {
    const { projectId } = useParams<{ projectId: string }>();
    const [stage, setStage] = useState<ProjectStage>({
        project_id: Number(projectId),
        project_area_id: 0,
        stage_name: '',
        stage_description: '',
        budget_value: undefined,
        change_note: undefined,
        stage_status: 'active',
    });

    const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
        const { name, value } = e.target;
        setStage((prev) => ({ ...prev, [name]: value }));
    };

    const handleSave = () => {
        onSave(stage);
        onClose();
    };

    if (!isOpen) return null;

    return (
        <div className="modal">
            <div className="modal-content">
                <h2>Edit Project Stage</h2>
                <form>
                    <input type="hidden" name="project_id" value={stage.project_id.toString()} />
                    <input type="hidden" name="project_area_id" value={stage.project_area_id.toString()} />
                    <div>
                        <label>Stage Name</label>
                        <input type="text" name="stage_name" value={stage.stage_name} onChange={handleChange} required />
                    </div>
                    <div>
                        <label>Stage Description</label>
                        <textarea name="stage_description" value={stage.stage_description} onChange={handleChange} required />
                    </div>
                    {userPermissions.canEditBudget && (
                        <div>
                            <label>Budget Value</label>
                            <input type="number" name="budget_value" value={stage.budget_value || ''} onChange={handleChange} />
                        </div>
                    )}
                    {userPermissions.canEditChangeNote && (
                        <div>
                            <label>Change Note</label>
                            <textarea name="change_note" value={stage.change_note || ''} onChange={handleChange} />
                        </div>
                    )}
                    <div>
                        <label>Stage Status</label>
                        <select name="stage_status" value={stage.stage_status} onChange={handleChange}>
                            <option value="active">Active</option>
                            <option value="inactive">Inactive</option>
                        </select>
                    </div>
                    <div className="modal-actions">
                        <button type="button" onClick={onClose}>Cancel</button>
                        <button type="button" onClick={handleSave}>Save</button>
                    </div>
                </form>
            </div>
        </div>
    );
};

export default ProjectStagesModal;