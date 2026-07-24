package org.iptime;

import java.text.DateFormat;
import java.util.Date;
import java.util.Enumeration;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

import javax.servlet.http.HttpServletRequest;

import org.json.JSONArray;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.ResponseBody;

@Controller
public class HomeController {
	
	@Autowired
	LoginService loginService;
	
	private static final Logger logger = LoggerFactory.getLogger(HomeController.class);

	@RequestMapping(value = "/", method = RequestMethod.GET)
	public String home(Locale locale, Model model) {
	    logger.info("Welcome home! The client locale is {}.", locale);
	
	    Date date = new Date();
	    DateFormat dateFormat =
	            DateFormat.getDateTimeInstance(DateFormat.LONG, DateFormat.LONG, locale);
	
	    String formattedDate = dateFormat.format(date);
	
	    model.addAttribute("serverTime", formattedDate);
	    model.addAttribute("login_YN", "Y");
	
	    return "login";
	}

	@RequestMapping(value = "/login.do", method = RequestMethod.POST)
	public String POST(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
	    
	    try {
	    	returnMap = loginService.submitUser(params);
	    	if("1111".equals(returnMap.get("code"))) {
	    		rs = "main";
	    		model.addAttribute("user_id", params.get("user_id"));
	    	} else {
	    		rs = "login";
	    		model.addAttribute("login_YN", "N");
	    	}
	    	
	    } catch(Exception e){
	    	rs = "login";
    		model.addAttribute("login_YN", "C");
	    }
	    
		return rs;
	}
	
	@RequestMapping(value = "/main.do", method = RequestMethod.GET)
	public String Main(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
	    
	    model.addAttribute("user_id", params.get("user_id"));
	    
		return "main";
	}
	
	@RequestMapping(value = "/table.do", method = RequestMethod.GET)
	public String Table(HttpServletRequest request, Locale locale, Model model) {
		JSONArray jsonArray = new JSONArray();
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
		
	    try {
	    	jsonArray = loginService.getTable();
	    	model.addAttribute("jsonArray", jsonArray);
	    	
	    } catch(Exception e){
	    	e.printStackTrace();
	    }
	    
	    model.addAttribute("user_id", params.get("user_id"));
	    
		return "table";
	}
	
	@RequestMapping(value = "/model.do", method = RequestMethod.GET)
	public String Model(HttpServletRequest request, Locale locale, Model model) {
		JSONArray jsonArray = new JSONArray();
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
		
	    try {
	    	jsonArray = loginService.getModel();
	    	model.addAttribute("jsonArray", jsonArray);
	    	
	    } catch(Exception e){
	    	e.printStackTrace();
	    }
	    
	    model.addAttribute("user_id", params.get("user_id"));
	    
		return "model";
	}
	
	@ResponseBody
	@RequestMapping(value = "/feedback.do", method = RequestMethod.POST)
	public String Feedback(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
	    
	    try {
	    	loginService.getFeedback(params);
	    	rs = "OK";
	    	
	    } catch(Exception e){
	    	e.printStackTrace();
	    	rs = "FAIL";
	    }
	    
	    model.addAttribute("user_id", params.get("user_id"));
	    
		return rs;
	}
	
	@ResponseBody
	@RequestMapping(value = "/switch.do", method = RequestMethod.POST)
	public String Switch(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
	    
	    try {
	    	loginService.getSwitch(params);
	    	rs = "OK";
	    	
	    } catch(Exception e){
	    	e.printStackTrace();
	    	rs = "FAIL";
	    }
	    
		return rs;
	}
	
	@RequestMapping(value = "/train.do", method = RequestMethod.GET)
	public String Train(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
	    
	    model.addAttribute("user_id", params.get("user_id"));
	    
		return "train";
	}
	
	@ResponseBody
	@RequestMapping(value = "/getTrain.do", method = RequestMethod.POST)
	public String getTrain(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames();
	    HashMap params = new HashMap();
	    HashMap returnMap = new HashMap<String, String>();
	    String rs = "";

	    while (enumber.hasMoreElements()) {
	        String key = enumber.nextElement().toString();
	        String value = request.getParameter(key);

	        params.put(key, value);  
	        
	    }
	    
	    try {
	    	loginService.getTrain(params);
	    	rs = "OK";
	    	
	    } catch(Exception e){
	    	e.printStackTrace();
	    	rs = "FAIL";
	    }
	    
		return rs;
	}
	
}
