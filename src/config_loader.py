"""Configuration loader for YAML job search settings."""

import yaml
from pathlib import Path
from typing import Dict, List, Any, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobSearchConfig:
    """Configuration for a single job search query."""
    
    def __init__(self, config_dict: Dict[str, Any]):
        self.role = config_dict.get("role", "")
        self.location = config_dict.get("location", "")
        self.time_filter = config_dict.get("time_filter")
        self.experience_level = config_dict.get("experience_level")
        self.remote_filter = config_dict.get("remote_filter")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "role": self.role,
            "location": self.location,
            "time_filter": self.time_filter,
            "experience_level": self.experience_level,
            "remote_filter": self.remote_filter
        }
    
    def build_search_url(self) -> str:
        """Build LinkedIn job search URL from parameters."""
        base_url = "https://www.linkedin.com/jobs/search/?"
        params = []
        
        if self.role:
            params.append(f"keywords={self.role.replace(' ', '%20')}")
        if self.location:
            params.append(f"location={self.location.replace(' ', '%20')}")
        
        # Time filter mapping
        time_map = {
            "24hr": "r86400",
            "week": "r604800",
            "month": "r2592000"
        }
        if self.time_filter and self.time_filter in time_map:
            params.append(f"f_TPR={time_map[self.time_filter]}")
        
        # Experience level mapping
        exp_map = {
            "internship": "1",
            "entry_level": "2",
            "associate": "3",
            "mid_senior": "4",
            "director": "5",
            "executive": "6"
        }
        if self.experience_level and self.experience_level in exp_map:
            params.append(f"f_E={exp_map[self.experience_level]}")
        
        # Remote filter mapping
        remote_map = {
            "on_site": "1",
            "remote": "2",
            "hybrid": "3"
        }
        if self.remote_filter and self.remote_filter in remote_map:
            params.append(f"f_WT={remote_map[self.remote_filter]}")
        
        return base_url + "&".join(params)


class Config:
    """Main configuration class."""
    
    def __init__(self, config_path: str = "config/jobs.yaml"):
        self.config_path = Path(config_path)
        self._load_config()
    
    def _load_config(self):
        """Load and validate YAML configuration."""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")
        
        with open(self.config_path, 'r') as f:
            config_data = yaml.safe_load(f)
        
        # Platform type
        self.platform_type = config_data.get("platform_type", "LINKEDIN_REGULAR")
        valid_platforms = ["LINKEDIN_REGULAR", "LINKEDIN_RECRUITER_CORPORATE", "LINKEDIN_RECRUITER_LITE"]
        if self.platform_type not in valid_platforms:
            raise ValueError(f"Invalid platform_type. Must be one of: {valid_platforms}")
        
        # Job searches
        job_searches_data = config_data.get("job_searches", [])
        if not job_searches_data:
            raise ValueError("At least one job search must be configured")
        
        self.job_searches: List[JobSearchConfig] = [
            JobSearchConfig(search) for search in job_searches_data
        ]
        
        # Max jobs per search
        self.max_jobs_per_search = config_data.get("max_jobs_per_search", 10)
        
        # Output configuration
        output_config = config_data.get("output", {})
        self.output_file_path = output_config.get("file_path", "data/jobs.json")
        self.output_append = output_config.get("append", False)
        
        # Browser configuration
        browser_config = config_data.get("browser", {})
        self.browser_headless = browser_config.get("headless")
        self.browser_timeout = browser_config.get("timeout", 30)
        
        logger.info(f"Loaded configuration from {self.config_path}")
        logger.info(f"Platform: {self.platform_type}")
        logger.info(f"Job searches: {len(self.job_searches)}")
        logger.info(f"Output: {self.output_file_path}")
    
    def get_job_searches(self) -> List[JobSearchConfig]:
        """Get list of job search configurations."""
        return self.job_searches
    
    def get_output_path(self) -> Path:
        """Get output file path."""
        output_path = Path(self.output_file_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        return output_path


