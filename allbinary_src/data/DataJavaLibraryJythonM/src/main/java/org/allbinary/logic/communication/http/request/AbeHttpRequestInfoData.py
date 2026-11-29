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
# package org.allbinary.logic.communication.http.request

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbeHttpRequestInfoData(object):
    instance = None

    def _init_fields(self):
        self.HTTP_USER_AGENT = "HTTP_USER_AGENT"
        self.REMOTE_ADDRESS = "REMOTE_ADDRESS"
        self.REMOTE_HOST = "REMOTE_HOST"
        self.REMOTE_HOST_BY_ADDRESS = "REMOTE_HOST_BY_ADDRESS"
        self.REMOTE_PORT = "REMOTE_PORT"
        self.REQUEST_FILE_PATH = "REQUEST_FILE_PATH"
    

    @staticmethod
    def getInstance():
        return AbeHttpRequestInfoData.instance
    

    def __init__(self):
        AbeHttpRequestInfoData._init_fields(self)


def _AbeHttpRequestInfoData_instance():
    return AbeHttpRequestInfoData()

lazy_static(AbeHttpRequestInfoData, "instance", _AbeHttpRequestInfoData_instance)

