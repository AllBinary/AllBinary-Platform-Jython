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
# package servlet.request

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.servlet.request.HttpServlet import HttpServlet


@java_inherited_overloads
class RequestHandler(HttpServlet):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        RequestHandler._java_defaults(self)
        super(RequestHandler, self).__init__()
        RequestHandler._init_fields(self)
    

    # throws ServletException
    @java_hints(config="ServletConfig")
    def init(self, config):
        java_super_call(super(RequestHandler, self), "init", config)
    

    def destroy(self):
        pass
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def processRequest(self, request, response):
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.control.workflow.WorkFlowInterface import WorkFlowInterface
        from ab.org.allbinary.logic.control.workflow.RequestWorkFlowFactory import RequestWorkFlowFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.abcs.globals.URLGLOBALS import URLGLOBALS
        try:
            response.setContentType("text/html")
            out = response.getWriter()
            workflowInterface = RequestWorkFlowFactory.getInstance(request, response, self.getServletConfig(), self.getServletContext())
            if workflowInterface is not None:
                out.print_(workflowInterface.process())
            out.flush()
            out.close()
        except LicensingException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SERVLETERROR):
                self.logUtil.put("Servlet LicensingException", self, "processRequest()", e)
            response.sendRedirect(URLGLOBALS.LICENSEERRORPAGE)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SERVLETERROR):
                self.logUtil.put("Servlet Exception", self, "processRequest()", e)
            response.sendRedirect(URLGLOBALS.ERRORPAGE)
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def doGet(self, request, response):
        self.processRequest(request, response)
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def doPost(self, request, response):
        self.processRequest(request, response)
    

    def getServletInfo(self):
        return "WorkFlow Request Handler"
# from java.io.PrintWriter import PrintWriter
# from java.io.IOException import IOException
# from java.net import *
# from javax.servlet import *
# from javax.servlet.http import *
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.workflow.WorkFlowInterface import WorkFlowInterface
# from org.allbinary.logic.control.workflow.RequestWorkFlowFactory import RequestWorkFlowFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from abcs.globals.URLGLOBALS import URLGLOBALS


