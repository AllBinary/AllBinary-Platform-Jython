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
# package org.allbinary.input.automation.module

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class DefaultListModelHelper(object):

    def _init_fields(self):
        if "defaultListModel" not in vars(self): self.defaultListModel = None
        if "vector" not in vars(self): self.vector = None
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        DefaultListModelHelper._init_fields(self)
        self.vector = BasicArrayListD()
        self.defaultListModel = DefaultListModel()
    

    def initDefaultModelList(self):
        self.defaultListModel = DefaultListModel()
        size = self.vector.size()
        for index in range(0, size):
            moduleName = self.vector.get(index)
            self.defaultListModel.addElement(moduleName)
    

    def getListModel(self):
        return self.defaultListModel
    

    @java_hints(string="str")
    def add(self, string):
        self.vector.add(string)
    

    @java_hints(string="str")
    def remove(self, string):
        self.vector.remove(string)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.swing.DefaultListModel import DefaultListModel
# from javax.swing.ListModel import ListModel
# from org.allbinary.logic.StdUtil import StdUtil


