# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.business.user

from __future__ import absolute_import, division, print_function, unicode_literals



class NewUserFactory(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def getInstance_j0():
        from ab.org.allbinary.business.user.modules.User import User
        return User()
    

    # throws Exception
    @staticmethod
    def getInstance_j1(transformInfoInterface):
        from ab.org.allbinary.business.user.CreateUserFactory import CreateUserFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        httpTransformInfoInterface = transformInfoInterface
        httpServletRequest = httpTransformInfoInterface.getPageContext().getRequest()
        hashMap = RequestParams(httpServletRequest).toHashMap()
        role = httpTransformInfoInterface.getPropertiesHashMap().get(unicode(UserRoleData.NAME))
        hashMap.put(unicode(UserRoleData.NAME), role)
        return CreateUserFactory.getInstance(hashMap)
    

    # throws Exception
    @staticmethod
    def getInstance_j2(httpServletRequest, propertiesHashMap):
        from ab.org.allbinary.business.user.CreateUserFactory import CreateUserFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        if propertiesHashMap is not None:
            requestHashMap = RequestParams(httpServletRequest).toHashMap()
            roleString = propertiesHashMap.get(unicode(UserRoleData.NAME))
            requestHashMap.put(unicode(UserRoleData.NAME), roleString)
            return CreateUserFactory.getInstance(requestHashMap)
        else:
            raise Exception("Null HashMap")

    @staticmethod
    def getInstance(*args):
        return getattr(NewUserFactory, "getInstance_j" + unicode(len(args)))(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.user.modules.User import User
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface


