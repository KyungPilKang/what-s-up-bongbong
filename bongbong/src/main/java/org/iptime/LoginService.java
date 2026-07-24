package org.iptime;

import java.util.HashMap;

import org.json.JSONArray;

public interface LoginService {
	
	public HashMap submitUser(HashMap params) throws Exception;
	
	public JSONArray getTable() throws Exception;
	
	public JSONArray getModel() throws Exception;
	
	public void getFeedback(HashMap params) throws Exception;
	
	public void getSwitch(HashMap params) throws Exception;
	
	public void getTrain(HashMap params) throws Exception;
	

}
