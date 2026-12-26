# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2019 AllBinary 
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
# package org.allbinary.android

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AndroidServicesUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.resourceUtil = ResourceUtil.getInstance()
        self.SERVICE_LIMIT_MAX = 1000
        self.IS_SERVICE_RUNNING = "isServiceRunning"
        self.SERVICE_NOT_FOUND_RUNNING = "Service not found Running: "

    def __init__(self):
        AndroidServicesUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AndroidServicesUtil.instance
    

    @java_hints(name="str")
    def isServiceRunning(self, name):
        from ab.java.util.List import List
        from ab.android.app.ActivityManager import ActivityManager
        from ab.android.app.ActivityManager.RunningServiceInfo import RunningServiceInfo
        from ab.android.content.ComponentName import ComponentName
        from ab.android.content.Context import Context
        activityManager = self.resourceUtil.getContext().getSystemService(Context.ACTIVITY_SERVICE)
        runningServicesList = activityManager.getRunningServices(self.SERVICE_LIMIT_MAX)
        runningServiceInfo = None
        serviceComponent = None
        serviceName = None
        size = runningServicesList.size()
        for index in range(0, size):
            runningServiceInfo = runningServicesList.get(index)
            serviceComponent = runningServiceInfo.service
            serviceName = unicode(serviceComponent)
            if serviceName.find(name) >= 0:
                return True
        self.logUtil.putF((self.SERVICE_NOT_FOUND_RUNNING if self.SERVICE_NOT_FOUND_RUNNING is not None else "null") + (name if name is not None else "null"), self, self.IS_SERVICE_RUNNING)
        return False
# from java.util.List import List
# from android.app.ActivityManager import ActivityManager
# from android.app.ActivityManager.RunningServiceInfo import RunningServiceInfo
# from android.content.ComponentName import ComponentName
# from android.content.Context import Context
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _AndroidServicesUtil_instance():
    return AndroidServicesUtil()

lazy_static(AndroidServicesUtil, "instance", _AndroidServicesUtil_instance)

