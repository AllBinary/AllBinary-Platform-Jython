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


class HttpData(object):
    instance = None

    def _init_fields(self):
        if "EQUALS" not in vars(self): self.EQUALS = None
        if "PARAM_SEP" not in vars(self): self.PARAM_SEP = None
        if "URL_PARAM_SEP" not in vars(self): self.URL_PARAM_SEP = None
        self.URL_LABEL = "Url: "
    

    @staticmethod
    def getInstance():
        return HttpData.instance
    

    def __init__(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        HttpData._init_fields(self)
        commonSeps = CommonSeps.getInstance()
        self.EQUALS = commonSeps.EQUALS
        self.PARAM_SEP = commonSeps.AMPERSAND
        self.URL_PARAM_SEP = commonSeps.QUESTION
# from org.allbinary.string.CommonSeps import CommonSeps


def _HttpData_instance():
    return HttpData()

lazy_static(HttpData, "instance", _HttpData_instance)

