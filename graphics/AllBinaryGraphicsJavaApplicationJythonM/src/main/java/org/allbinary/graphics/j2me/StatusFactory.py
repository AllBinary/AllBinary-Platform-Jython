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
# package org.allbinary.graphics.j2me

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class StatusFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.SETSTATUS = "setStatus"
        self.STATUS_LABEL = "Status: "

    def __init__(self):
        StatusFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return StatusFactory.instance
    

    def setStatusNoLog(self, status):
        from ab.org.allbinary.graphics.j2me.MyFrame import MyFrame
        MyFrame.statusJLabel.setText(status)
    

    def setStatus(self, status):
        self.setStatusNoLog(status)
        self.logUtil.putF(self.STATUS_LABEL + status, self, self.SETSTATUS)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _StatusFactory_instance():
    return StatusFactory()

lazy_static(StatusFactory, "instance", _StatusFactory_instance)

