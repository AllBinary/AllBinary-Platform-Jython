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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.automation.module.InputAutomationModuleFactoryInterface import InputAutomationModuleFactoryInterface


@java_inherited_overloads
class AbstractInputAutomationFactory(InputAutomationModuleFactoryInterface):
    def _java_defaults(self):
        vars(self).setdefault("name", None)
        vars(self).setdefault("jPanel", None)
        vars(self).setdefault("helpSet", None)

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "jPanel" not in vars(self): self.jPanel = None
        if "helpSet" not in vars(self): self.helpSet = None

    def __init__(self, *args):
        if len(args) == 3:
            AbstractInputAutomationFactory._constructor3(self, *args)
        elif len(args) == 2:
            AbstractInputAutomationFactory._constructor2(self, *args)
    

    @java_hints(name="str", jPanel="JPanel", helpSet="HelpSet")
    def _constructor3(self, name, jPanel, helpSet):
        AbstractInputAutomationFactory._java_defaults(self)
        super(AbstractInputAutomationFactory, self).__init__()
        AbstractInputAutomationFactory._init_fields(self)
        self.name = name
        self.jPanel = jPanel
        self.helpSet = helpSet
    

    @java_hints(name="str", jPanel="JPanel")
    def _constructor2(self, name, jPanel):
        AbstractInputAutomationFactory._java_defaults(self)
        from ab.java.net.URL import URL
        from ab.org.allbinary.logic.java.help.JavaHelpUtil import JavaHelpUtil
        super(AbstractInputAutomationFactory, self).__init__()
        AbstractInputAutomationFactory._init_fields(self)
        self.name = name
        self.jPanel = jPanel
        url = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(self), "/help/Help.hs", False)
        self.helpSet = JavaHelpUtil.getInstance().getHelpSet(url)
    

    def getName(self):
        return self.name
    

    def getConfigurationJPanel(self):
        return self.jPanel
    

    def getHelpSet(self):
        return self.helpSet
# from java.net.URL import URL
# from javax.help.HelpSet import HelpSet
# from javax.swing.JPanel import JPanel
# from org.allbinary.logic.java.help.JavaHelpUtil import JavaHelpUtil


