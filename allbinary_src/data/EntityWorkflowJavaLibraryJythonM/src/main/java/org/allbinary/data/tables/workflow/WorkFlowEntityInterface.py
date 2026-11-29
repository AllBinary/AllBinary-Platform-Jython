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
# package org.allbinary.data.tables.workflow

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class WorkFlowEntityInterface(BasicDataTableInterface):
    

    def get_j1(self, storeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception, LicensingException
    def get_j2(self, name, storeName):
        from ab.org.allbinary.logic.control.workflow.WorkFlowInterface import WorkFlowInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        raise NotImplementedError()

    def get(self, *args):
        implementation = WorkFlowEntityInterface.__dict__.get("get_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkFlowEntityInterface)(*args)
        return super(WorkFlowEntityInterface, self).get(*args)
    

    def delete(self, name, storeName):
        raise NotImplementedError()
    

    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.control.workflow.WorkFlowInterface import WorkFlowInterface
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


