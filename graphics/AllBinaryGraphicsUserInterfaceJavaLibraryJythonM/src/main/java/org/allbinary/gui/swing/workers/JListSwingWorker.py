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
# package org.allbinary.gui.swing.workers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from javax.swing.SwingWorker import SwingWorker


@java_inherited_overloads
class JListSwingWorker(SwingWorker):
    def _java_defaults(self):
        vars(self).setdefault("jList", None)
        vars(self).setdefault("listModel", None)

    def _init_fields(self):
        if "jList" not in vars(self): self.jList = None
        if "listModel" not in vars(self): self.listModel = None
    

    @java_hints(jList="JList", listModel="ListModel")
    def __init__(self, jList, listModel):
        JListSwingWorker._java_defaults(self)
        super(JListSwingWorker, self).__init__()
        JListSwingWorker._init_fields(self)
        self.setJList(jList)
        self.setListModel(listModel)
    

    def doInBackground(self):
        return None
    

    def done(self):
        self.getJList().setModel(self.getListModel())
    

    def getJList(self):
        return self.jList
    

    @java_hints(jList="JList")
    def setJList(self, jList):
        self.jList = jList
    

    def getListModel(self):
        return self.listModel
    

    @java_hints(listModel="ListModel")
    def setListModel(self, listModel):
        self.listModel = listModel
# from javax.swing.JList import JList
# from javax.swing.ListModel import ListModel


