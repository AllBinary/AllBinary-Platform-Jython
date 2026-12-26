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
# package org.allbinary.logic.control.workflow

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class RequestWorkFlowFactory(object):
    

    def __init__(self):
        pass
    

    # throws Exception, LicensingException
    @staticmethod
    @java_hints(request="ServletRequest", response="ServletResponse", servletConfig="ServletConfig", servletContext="ServletContext")
    def getInstance_j4(request, response, servletConfig, servletContext):
        from ab.org.allbinary.data.tables.workflow.WorkFlowEntityFactory import WorkFlowEntityFactory
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        httpRequest = request
        requestCommand = httpRequest.getPathInfo()
        index = requestCommand.find(AbPathData.getInstance().SEPARATOR)
        storeName = java_substring(requestCommand, 0, index)
        requestName = java_substring(requestCommand, index, len(requestCommand))
        return WorkFlowEntityFactory.getInstance().create2().get(requestName, storeName)
    

    # throws Exception, LicensingException
    @staticmethod
    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def getInstance_j2(hashMap, pageContext):
        from ab.org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tables.workflow.WorkFlowEntityFactory import WorkFlowEntityFactory
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        workFlowName = pageContext.getRequest().getParameter(WorkFlowData.getInstance().NAME)
        weblisketSession = WeblisketSession(hashMap, pageContext)
        storeName = weblisketSession.getStoreName()
        return WorkFlowEntityFactory.getInstance().create2().get(workFlowName, storeName)

    @staticmethod
    def getInstance(*args):
        return getattr(RequestWorkFlowFactory, "getInstance_j" + unicode(len(args)))(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.ServletConfig import ServletConfig
# from javax.servlet.ServletContext import ServletContext
# from javax.servlet.ServletRequest import ServletRequest
# from javax.servlet.ServletResponse import ServletResponse
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.data.tables.workflow.WorkFlowEntityFactory import WorkFlowEntityFactory
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


