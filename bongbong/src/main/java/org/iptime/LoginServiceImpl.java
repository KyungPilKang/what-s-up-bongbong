package org.iptime;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.net.HttpURLConnection;
import java.net.MalformedURLException;
import java.net.URL;
import java.util.HashMap;

import org.iptime.mapper.LoginMapper;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class LoginServiceImpl implements LoginService{
	
	@Autowired
	LoginMapper loginMapper;

	@Override
	public HashMap submitUser(HashMap params) throws Exception{
		HashMap resultMap = new HashMap<String, String>();
		String rs = "";
		HashMap returnMap = new HashMap<String, String>();
		
		resultMap = loginMapper.submitUser(params);
		
		if(params.get("user_pw").equals(resultMap.get("user_pw"))) {
			returnMap.put("code", "1111");
			returnMap.put("user_id", resultMap.get("user_id"));
			
		} else {
			returnMap.put("code", "9999");
			
		}
		
		return returnMap;
	}
	

	@Override
	public JSONArray getTable() throws Exception {
		JSONObject jsonParam = new JSONObject();
		JSONArray jsonArray = new JSONArray();
		
		jsonArray = callApiPost(jsonParam, "http://34.81.101.73:8080/notification_history");
		
		return jsonArray;
	}
	
	@Override
	public void getFeedback(HashMap params) throws Exception {
		JSONObject jsonParam = new JSONObject();
		JSONObject reqJson = new JSONObject();
		
		jsonParam.put("false_notifications", params.get("form1"));
		
		reqJson = callApiPostJson(jsonParam, "http://34.81.101.73:8080/feedback");
		
	}
	
	@Override
	public JSONArray getModel() throws Exception {
		JSONObject jsonParam = new JSONObject();
		JSONArray jsonArray = new JSONArray();
		
		jsonArray = callApiPost(jsonParam, "http://34.81.101.73:8080/models");
		
		return jsonArray;
	}
	
	@Override
	public void getSwitch(HashMap params) throws Exception {
		JSONObject jsonParam = new JSONObject();
		JSONObject reqJson = new JSONObject();
		
		jsonParam.put("version", params.get("form1"));
		
		reqJson = callApiPostJson(jsonParam, "http://34.81.101.73:8080/switch_model");
		
	}
	
	@Override
	public void getTrain(HashMap params) throws Exception {
		JSONObject jsonParam = new JSONObject();
		JSONObject reqJson = new JSONObject();
		
		jsonParam.put("model_id", params.get("form1"));
		
		reqJson = callApiPostJson(jsonParam, "http://34.81.101.73:8080/train");
		
	}
	
	public static JSONArray callApiPost(JSONObject params, String StringUrl){
        
        HttpURLConnection conn = null;
        JSONArray responseJson = null;
        
        try {
            //URL 설정
            URL url = new URL(StringUrl);
 
            conn = (HttpURLConnection) url.openConnection();
            
            conn.setRequestMethod("GET");
            conn.setRequestProperty("Content-Type", "application/json");
            conn.setDoOutput(true);
            
            BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(conn.getOutputStream()));
                 
            bw.write(params.toString());
            bw.flush();
            bw.close();
            
            // 보내고 결과값 받기
            int responseCode = conn.getResponseCode();
            if (responseCode == 200) {
                 BufferedReader br = new BufferedReader(new InputStreamReader(conn.getInputStream()));
                StringBuilder sb = new StringBuilder();
                String line = "";
                while ((line = br.readLine()) != null) {
                    sb.append(line);
                }
                responseJson = new JSONArray(sb.toString());
                
            } 
        } catch (MalformedURLException e) {
            e.printStackTrace();
        } catch (IOException e) {
            e.printStackTrace();
        } catch (JSONException e) {
            e.printStackTrace();
        }
        return responseJson;
        		
    }
	
	public static JSONObject callApiPostJson(JSONObject params, String StringUrl){
        
        HttpURLConnection conn = null;
        JSONObject responseJson = null;
        
        try {
            //URL 설정
            URL url = new URL(StringUrl);
 
            conn = (HttpURLConnection) url.openConnection();
            
            conn.setRequestMethod("GET");
            conn.setRequestProperty("Content-Type", "application/json");
            conn.setDoOutput(true);
            
            BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(conn.getOutputStream()));
                 
            bw.write(params.toString());
            bw.flush();
            bw.close();
            
            // 보내고 결과값 받기
            int responseCode = conn.getResponseCode();
            if (responseCode == 200) {
                 BufferedReader br = new BufferedReader(new InputStreamReader(conn.getInputStream()));
                StringBuilder sb = new StringBuilder();
                String line = "";
                while ((line = br.readLine()) != null) {
                    sb.append(line);
                }
                responseJson = new JSONObject(sb.toString());
                
            } 
        } catch (MalformedURLException e) {
            e.printStackTrace();
        } catch (IOException e) {
            e.printStackTrace();
        } catch (JSONException e) {
            e.printStackTrace();
        }
        return responseJson;
        		
    }

}
