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
# package org.allbinary.input.automation.osgi

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class DesktopBundle(object):
    DESKTOP_SYMBOLIC_NAME = "org.knopflerfish.bundle.desktop"

    def _init_fields(self):
        if "bundle" not in vars(self): self.bundle = None
    

    def __init__(self):
        from ab.org.osgi.framework.Bundle import Bundle
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.bundle.input.automation.InputAutomationBundleActivator import InputAutomationBundleActivator
        from ab.org.allbinary.gui.dialog.BasicTextJDialog import BasicTextJDialog
        DesktopBundle._init_fields(self)
        bundleContext = InputAutomationBundleActivator.getBundleContext()
        if bundleContext is not None:
            bundleArray = bundleContext.getBundles()
            for index in range(0, len(bundleArray)):
                bundle = bundleArray[index]
                symbolicName = bundle.getSymbolicName()
                if java_compare_to(symbolicName, DesktopBundle.DESKTOP_SYMBOLIC_NAME) == 0:
                    self.bundle = bundle
        else:
            textJDialog = BasicTextJDialog("BundlContext is Null")
            textJDialog.setVisible(True)
    

    # throws Exception
    def start(self):
        self.bundle.start()
# from javax.swing.JDialog import JDialog
# from org.osgi.framework.Bundle import Bundle
# from org.osgi.framework.BundleContext import BundleContext
# from bundle.input.automation.InputAutomationBundleActivator import InputAutomationBundleActivator
# from org.allbinary.gui.dialog.BasicTextJDialog import BasicTextJDialog


