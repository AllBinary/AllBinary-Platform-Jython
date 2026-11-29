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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class WorkFlowData(object):
    instance = None

    def _init_fields(self):
        self.WORKFLOWS = "WORKFLOWS"
        self.WORKFLOW = "WORKFLOW"
        self.NAME = "WORKFLOW_NAME"
        self.DATA = "WORKFLOW_DATA"
    

    @staticmethod
    def getInstance():
        return WorkFlowData.instance
    

    def __init__(self):
        WorkFlowData._init_fields(self)


def _WorkFlowData_instance():
    return WorkFlowData()

lazy_static(WorkFlowData, "instance", _WorkFlowData_instance)

