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
# package org.allbinary.logic.java.help

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class JavaHelpUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.point = Point(0, 0)
        self.dimension = Dimension(640, 480)
        self.contextSensitiveHelpActionEvent = ActionEvent(JLabel(), ActionEvent.ACTION_FIRST, None)
        self.commonStrings = CommonStrings.getInstance()
    

    @staticmethod
    def getInstance():
        return JavaHelpUtil.instance
    

    def __init__(self):
        JavaHelpUtil._init_fields(self)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(filePath="str")
    def getHelpSet_j1_1(self, filePath):
        from ab.java.io.File import File
        from ab.java.net.URL import URL
        try:
            helpSetURI = File(filePath).toURI()
            helpSetURL = helpSetURI.toURL()
            return (getattr(self, "getHelpSet_j1_2", self.getHelpSet) if type(self).__name__ == "JavaHelpUtil" else self.getHelpSet)(helpSetURL)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, JavaHelpUtil.getInstance(), "set", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(url="URL")
    def getHelpSet_j1_2(self, url):
        from ab.java.net.URL import URL
        try:
            return HelpSet(None, url)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, JavaHelpUtil.getInstance(), "set", e)
            return None

    def getHelpSet(self, *args):
        if len(args) == 1 and True and (args[0] is None or isinstance(args[0], basestring)):
            return JavaHelpUtil.__dict__["getHelpSet_j1_1"].__get__(self, JavaHelpUtil)(*args)
        if len(args) == 1:
            return JavaHelpUtil.__dict__["getHelpSet_j1_2"].__get__(self, JavaHelpUtil)(*args)
        implementation = JavaHelpUtil.__dict__.get("getHelpSet_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JavaHelpUtil)(*args)
        return super(JavaHelpUtil, self).getHelpSet(*args)
    

    @java_hints(helpSet="HelpSet")
    def show(self, helpSet):
        try:
            helpBroker = helpSet.createHelpBroker()
            helpBroker.setLocation(self.point)
            helpBroker.setSize(self.dimension)
            CSH.DisplayHelpFromSource(helpBroker).actionPerformed(self.contextSensitiveHelpActionEvent)
            self.logUtil.putF("CSH Action", JavaHelpUtil.getInstance(), "show")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, JavaHelpUtil.getInstance(), "show", e)
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        try:
            javaHelpUtil = JavaHelpUtil.getInstance()
            javaHelpUtil.show((getattr(javaHelpUtil, "getHelpSet_j1_1", javaHelpUtil.getHelpSet) if type(javaHelpUtil).__name__ == "JavaHelpUtil" else javaHelpUtil.getHelpSet)("G:/mnt/bc/mydev/working/automation/InputAutomationJavaApplication/AllBinaryInputAutomationHelp/AllBinaryInputAutomation.hs"))
        except Exception as e:
            pass
# from java.awt.Point import Point
# from java.awt.Dimension import Dimension
# from java.awt.event.ActionEvent import ActionEvent
# from java.io.File import File
# from java.net.URI import URI
# from java.net.URL import URL
# from javax.help.CSH import CSH
# from javax.help.HelpBroker import HelpBroker
# from javax.help.HelpSet import HelpSet
# from javax.swing.JLabel import JLabel
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _JavaHelpUtil_instance():
    return JavaHelpUtil()

lazy_static(JavaHelpUtil, "instance", _JavaHelpUtil_instance)

