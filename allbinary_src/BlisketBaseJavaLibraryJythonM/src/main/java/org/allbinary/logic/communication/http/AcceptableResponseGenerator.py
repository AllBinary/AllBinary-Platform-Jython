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
# package org.allbinary.logic.communication.http

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AcceptableResponseGenerator(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return AcceptableResponseGenerator.instance
    

    def __init__(self):
        AcceptableResponseGenerator._init_fields(self)
    

    # throws Exception
    def get(self, httpServletRequest):
        from ab.org.allbinary.logic.communication.http.AcceptableResponseUtil import AcceptableResponseUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        commonStrings = CommonStrings.getInstance()
        try:
            acceptableResponseUtil = AcceptableResponseUtil.getInstance()
            acceptable = httpServletRequest.getHeader("accept")
            result = acceptableResponseUtil.getTagName(0)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTP):
                self.logUtil.putF("Request Type: " + acceptable, self, commonStrings.GET)
            if acceptable is not None:
                size = acceptableResponseUtil.size()
                for index in range(0, size):
                    if ((acceptable > acceptableResponseUtil.get(index)) - (acceptable < acceptableResponseUtil.get(index))) == 0:
                        result = acceptableResponseUtil.getTagName(index)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTP):
                self.logUtil.putF("Response Type: " + result, self, commonStrings.GET)
            return result
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET, e)
            raise e
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _AcceptableResponseGenerator_instance():
    return AcceptableResponseGenerator()

lazy_static(AcceptableResponseGenerator, "instance", _AcceptableResponseGenerator_instance)

