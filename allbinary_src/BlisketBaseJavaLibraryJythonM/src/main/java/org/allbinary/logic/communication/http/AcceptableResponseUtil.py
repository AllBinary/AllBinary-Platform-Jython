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


class AcceptableResponseUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.candidateVector = BasicArrayListD()
        self.tagNameVector = BasicArrayListD()

    def __init__(self):
        AcceptableResponseUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AcceptableResponseUtil.instance
    

    @staticmethod
    def _static_init():
        from ab.org.allbinary.TsUtil import TsUtil
        TsUtil.getInstance().hashCode(AcceptableResponseFactory.getInstance().HTML)
    

    def get(self, index):
        return self.candidateVector.get(index)
    

    def getTagName(self, index):
        return self.tagNameVector.get(index)
    

    def size(self):
        return self.candidateVector.size()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.StdUtil import StdUtil
from ab.org.allbinary.logic.communication.http.AcceptableResponseFactory import AcceptableResponseFactory


def _AcceptableResponseUtil_instance():
    return AcceptableResponseUtil()

lazy_static(AcceptableResponseUtil, "instance", _AcceptableResponseUtil_instance)

AcceptableResponseUtil._static_init()

