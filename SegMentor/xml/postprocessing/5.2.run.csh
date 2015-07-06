#! /bin/csh -f
#*********************************************************************
#                                                     21 December 2012
#               Andrew J. Worth
#               andy@neuromorphometrics.com
#
#               Neuromorphometrics
#               22 Westminster Street
#               Somerville, MA  02144-1630  USA
#
#               http://neuromorphometrics.com
#
#*********************************************************************
#*                                                                   *
#*  (c) Copyright 2012 Neuromorphometrics      All rights reserved   *
#*                                                                   *
#*********************************************************************

# run this file from the main project directory

set NVM = ~/Development/src/NVM-osx/nvm.app/Contents/MacOS/nvm

#setenv MallocScribble yes
#setenv MallocPreScribble yes
#setenv MallocGuardEdges yes
#setenv MallocStackLogging yes
#setenv MallocStackLoggingNoCompact yes
#setenv MallocErrorAbort yes

set HERE = `pwd`
echo HERE is $HERE
set ME = $HERE/$0
echo ME is $ME

set DATE = `date '+%y%m%d%H%M%S'`

set PID  = $1
set SCN  = $2
set SEG  = $3

echo Now doing: $PID $SCN 

set RUNFILE = Data/$PID/$SCN/status/running.5.2
echo " "
echo " Creating run file, $RUNFILE"
echo "------------------------------------------------------------"
date > $RUNFILE

echo " "
echo " Saving outlines as NIfTI"
echo "------------------------------------------------------------"
$NVM -outlineMult 2 -dontCrop -noUI -noReRun -v -loadScript xml/postprocessing/5.2.e1.SaveResultsAsNIFTI.xml -seg $SEG $PID $SCN

# The end of that script runs the second script, 5.2.e2.SaveResultsAsNIFTI.xml
# which saves the scan as NIfTI and tars the NIFTI folder

# Now wait for the run file to be deleted by the 2nd script before returning
# so what called us will know it is done
while ( -e $RUNFILE )
  sleep 1
end

echo ""
echo "------------------------------------------------------------"
echo " All Done with 5.2.run.csh"
echo "------------------------------------------------------------"
echo ""
