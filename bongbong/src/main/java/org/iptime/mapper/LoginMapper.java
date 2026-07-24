package org.iptime.mapper;

import java.util.HashMap;

import org.springframework.stereotype.Repository;

@Repository
public interface LoginMapper {
	
	public HashMap submitUser(HashMap params);

}
