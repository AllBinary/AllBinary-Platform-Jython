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
# package org.allbinary.input.automation.module.osgi

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import os
import platform
import threading
from ab.org.allbinary.thread.RunnableInterface import RunnableInterface


class InputAutomationNewBundleRunnable(RunnableInterface):
    FILE = "file:"
    JAR_DIR_PROP = "org.knopflerfish.gosg.jars"
    INPUT_AUTMATION_MODULE_BUNDLE_JAR_PATH = "ia/auto"
    MODULES_START_LEVEL = 8
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "inputAutomationBundleActivator" not in vars(self): self.inputAutomationBundleActivator = None
        if "running" not in vars(self): self.running = False
        if "fileBasicArrayList" not in vars(self): self.fileBasicArrayList = None
    

    @java_hints(inputAutomationBundleActivator="InputAutomationBundleActivator")
    def __init__(self, inputAutomationBundleActivator):
        from ab.bundle.input.automation.InputAutomationBundleActivator import InputAutomationBundleActivator
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        InputAutomationNewBundleRunnable._init_fields(self)
        self.inputAutomationBundleActivator = inputAutomationBundleActivator
        self.fileBasicArrayList = BasicArrayListD()
    

    # throws Exception
    @java_hints(thread="JavaThread")
    def setThread(self, thread):
        pass
    

    def isRunning(self):
        with self._lock:
            return InputAutomationNewBundleRunnable.__dict__["_isRunning_unlocked"].__get__(self, InputAutomationNewBundleRunnable)()

    def _isRunning_unlocked(self):
        return self.running
    

    @java_hints(running="bool")
    def setRunning(self, running):
        with self._lock:
            return InputAutomationNewBundleRunnable.__dict__["_setRunning_unlocked"].__get__(self, InputAutomationNewBundleRunnable)(running)

    @java_hints(running="bool")
    def _setRunning_unlocked(self, running):
        self.running = running
    

    # throws Exception
    def updateModules(self):
        from ab.java.net.URL import URL
        from ab.org.osgi.framework.Bundle import Bundle
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.logUtil.putF(self.commonStrings.START, self, "updateModules")
        list_ = self.findNewModules()
        size = list_.size()
        bundle = None
        for index in range(0, size):
            bundle = self.install(list_.get(index))
            if bundle is not None:
                bundle.start(InputAutomationNewBundleRunnable.MODULES_START_LEVEL)
    

    # throws Exception
    def getAllJarSymbolicNameHashMap(self):
        from ab.java.io.File import File
        from ab.java.io.FileInputStream import FileInputStream
        from ab.java.net.URL import URL
        from ab.java.util.HashMap import HashMap
        from ab.java.util.jar.JarInputStream import JarInputStream
        from ab.java.util.jar.Manifest import Manifest
        from ab.org.osgi.framework.Constants import Constants
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.logUtil.putF(self.commonStrings.START, self, "getAllJarSymbolicNameHashMap")
        hashMap = StdUtil.getInstance().createHashMap()
        jarFileBasicArrayList = self.getJarModuleFileBasicArrayList()
        self.logUtil.putF("Jar Module Files: " + java_str(jarFileBasicArrayList), self, "getAllJarSymbolicNameHashMap")
        size = jarFileBasicArrayList.size()
        file = None
        for index in range(0, size):
            file = jarFileBasicArrayList.get(index)
            if not (java_predicate(file, "isDirectory")):
                fileInputStream = FileInputStream(file)
                jarInputStream = JarInputStream(fileInputStream)
                manifest = jarInputStream.getManifest()
                if manifest is None:
                    pass
                else:
                    symbolicName = manifest.getMainAttributes().getValue(Constants.BUNDLE_SYMBOLICNAME)
                    if symbolicName is not None:
                        hashMap.put(symbolicName, URL((InputAutomationNewBundleRunnable.FILE if InputAutomationNewBundleRunnable.FILE is not None else "null") + (_js if [_js for _js in (file.getAbsolutePath(),)][0] is not None else "null")))
        return hashMap
    

    def getJarModuleFileBasicArrayList(self):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
        from ab.org.allbinary.logic.io.file.filter.BasicFileFilterUtil import BasicFileFilterUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.logUtil.putF(self.commonStrings.START, self, "getJarModuleFileBasicArrayList")
        baseJarPath = System.getProperty(InputAutomationNewBundleRunnable.JAR_DIR_PROP)
        if baseJarPath.startswith(InputAutomationNewBundleRunnable.FILE):
            baseJarPath = java_substring(baseJarPath, len(InputAutomationNewBundleRunnable.FILE))
        jarFileFilter = BasicFileFilterUtil.getInstance(".jar")
        path = (baseJarPath if baseJarPath is not None else "null") + (InputAutomationNewBundleRunnable.INPUT_AUTMATION_MODULE_BUNDLE_JAR_PATH if InputAutomationNewBundleRunnable.INPUT_AUTMATION_MODULE_BUNDLE_JAR_PATH is not None else "null")
        self.logUtil.putF("Path: " + (path if path is not None else "null"), self, "getJarModuleFileBasicArrayList")
        file = File(path)
        self.logUtil.putF("File: " + (_js if [_js for _js in (file.getAbsolutePath(),)][0] is not None else "null") + " isDirectory: " + java_str(java_predicate(file, "isDirectory")), self, "getJarModuleFileBasicArrayList")
        return SubDirectory.getInstance().search(jarFileFilter, FileWrapperUtil.wrapFile(file))
    

    # throws Exception
    def getInstalledJarSymbolicNameBasicArrayList(self):
        from ab.org.osgi.framework.Bundle import Bundle
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.bundle.input.automation.InputAutomationBundleActivator import InputAutomationBundleActivator
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil.putF(self.commonStrings.START, self, "getInstalledJarSymbolicNameBasicArrayList")
        vector = BasicArrayListD()
        bundleContext = InputAutomationBundleActivator.getBundleContext()
        bundleArray = bundleContext.getBundles()
        if bundleArray is not None:
            self.logUtil.putF("bundleArray: " + unicode(len(bundleArray)), self, "getInputAutomationModuleServices")
            for index in range(0, len(bundleArray)):
                bundle = bundleArray[index]
                vector.add(bundle.getSymbolicName())
        return vector
    

    # throws Exception
    @java_hints(symbolicName="str")
    def isInstalled(self, symbolicName):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().START,)][0] is not None else "null") + (symbolicName if symbolicName is not None else "null"), self, "isInstalled")
        list_ = self.getInstalledJarSymbolicNameBasicArrayList()
        size = list_.size()
        nextSymbolicName = None
        for index in range(0, size):
            nextSymbolicName = list_.get(index)
            if java_compare_to(nextSymbolicName, symbolicName) == 0:
                return True
        return False
    

    # throws Exception
    def findNewModules(self):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil.putF(self.commonStrings.START, self, "findNewModules")
        vector = BasicArrayListD()
        hashMap = self.getAllJarSymbolicNameHashMap()
        self.logUtil.putF("All: " + java_str(hashMap), self, "findNewModules")
        set = hashMap.keySet()
        symbolicNameArray = set.toArray()
        size = len(symbolicNameArray)
        for index in range(0, size):
            symbolicName = symbolicNameArray[index]
            if not (self.isInstalled(symbolicName)):
                vector.add(hashMap.get(symbolicName))
        return vector
    

    # throws Exception
    @java_hints(url="URL")
    def install(self, url):
        from ab.java.net.URL import URL
        from ab.org.osgi.framework.Bundle import Bundle
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.bundle.input.automation.InputAutomationBundleActivator import InputAutomationBundleActivator
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().START,)][0] is not None else "null") + java_str(url), self, "install")
        bundleContext = InputAutomationBundleActivator.getBundleContext()
        return bundleContext.installBundle(unicode(url))
    

    def run(self):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.RUN)
            self.setRunning(True)
            timeHelper = TimeDelayHelper(1000)
            while java_predicate(self, "isRunning"):
                timeHelper.setStartTimeTNT()
                self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().ELAPSED,)][0] is not None else "null") + java_str(timeHelper.getElapsedTNT()), self, self.commonStrings.RUN)
                self.updateModules()
                break
            self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from java.io.File import File
# from java.io.FileFilter import FileFilter
# from java.io.FileInputStream import FileInputStream
# from java.net.URL import URL
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from java.util.jar.JarInputStream import JarInputStream
# from java.util.jar.Manifest import Manifest
# from org.osgi.framework.Bundle import Bundle
# from org.osgi.framework.BundleContext import BundleContext
# from org.osgi.framework.Constants import Constants
# from bundle.input.automation.InputAutomationBundleActivator import InputAutomationBundleActivator
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
# from org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
# from org.allbinary.logic.io.file.filter.BasicFileFilterUtil import BasicFileFilterUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


