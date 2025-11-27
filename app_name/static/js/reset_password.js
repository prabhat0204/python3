import React, { useState } from 'react';
import axios from 'axios';
import './reset_password.css';

interface ResetPasswordFormProps {
    onSuccess: () => void;
}

const ResetPasswordForm: React.FC<ResetPasswordFormProps> = ({ onSuccess }) => {
    const [password, setPassword] = useState<string>('');
    const [passwordConf, setPasswordConf] = useState<string>('');
    const [validationMessages, setValidationMessages] = useState<string[]>([]);

    const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setValidationMessages([]);

        try {
            const response = await axios.post('/api/password-reset', {
                password,
                password_conf: passwordConf,
            });

            if (response.status === 200) {
                onSuccess();
            }
        } catch (error) {
            if (axios.isAxiosError(error) && error.response && error.response.data) {
                const errors: string[] = error.response.data.errors;
                setValidationMessages(errors);
            } else {
                setValidationMessages(['An unexpected error occurred. Please try again.']);
            }
        }
    };

    return (
        <form id="reset-password-form" onSubmit={handleSubmit}>
            <div>
                <label htmlFor="password">Password:</label>
                <input
                    type="password"
                    id="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                />
            </div>
            <div>
                <label htmlFor="password_conf">Confirm Password:</label>
                <input
                    type="password"
                    id="password_conf"
                    value={passwordConf}
                    onChange={(e) => setPasswordConf(e.target.value)}
                    required
                />
            </div>
            <button type="submit">Reset Password</button>
            {validationMessages.length > 0 && (
                <div id="validation-messages">
                    {validationMessages.map((msg, index) => (
                        <p key={index}>{msg}</p>
                    ))}
                </div>
            )}
        </form>
    );
};

export default ResetPasswordForm;